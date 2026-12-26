import * as fs from "node:fs";
import * as path from "node:path";

type MarkdownNode = {
  type: string;
  url?: string;
  lang?: string | null;
  value?: string;
  data?: object;
  children?: MarkdownNode[];
};

type MarkdownFile = {
  path?: unknown;
};

type LocalTarget = {
  pathname: string;
  suffix: string;
};

type RemarkLocalMarkdownLinksOptions = {
  docsRoot: string;
  base?: string;
};

/**
 * Rewrite repository-relative Markdown links to the target page's public route
 *
 * Source files keep `.md` links for GitHub and checkout readers. During the build, this adapter reads target frontmatter and writes a site route under the configured Astro base with a trailing slash, so links reach their destination without a slash redirect.
 */
export default function remarkLocalMarkdownLinks({
  docsRoot,
  base = "/",
}: RemarkLocalMarkdownLinksOptions): (tree: MarkdownNode, file: MarkdownFile) => void {
  const root = path.resolve(docsRoot);
  const checklist = path.resolve(root, "../examples/checklist_bot.py");
  const routeCache = new Map<string, string>();

  return (tree, file) => {
    if (typeof file.path !== "string") {
      return;
    }
    const source = path.resolve(file.path);
    const sourceRoute = routeFor(source);
    if (sourceRoute.startsWith("/blog/") && tree.children) {
      // A hard line break in a long-form article separates paragraphs on the website
      tree.children = tree.children.flatMap((node) => {
        if (node.type !== "paragraph" || !node.children?.some((child) => child.type === "break")) {
          return [node];
        }
        const paragraphs: MarkdownNode[] = [];
        let children: MarkdownNode[] = [];
        for (const child of node.children) {
          if (child.type === "break") {
            paragraphs.push({ type: "paragraph", children });
            children = [];
          } else {
            children.push(child);
          }
        }
        if (children.length) {
          paragraphs.push({ type: "paragraph", children });
        }
        return paragraphs;
      });
    }
    visit(tree, (node) => {
      if (node.type === "table") {
        labelColumns(node, sourceRoute.startsWith("/blog/"));
      }
      if (node.type === "html" && node.value?.trim() === "<!-- include checklist_bot.py -->") {
        node.type = "code";
        node.lang = "python";
        node.value = fs.readFileSync(checklist, "utf8").trimEnd();
        return;
      }
      if ((node.type !== "link" && node.type !== "definition") || typeof node.url !== "string") {
        return;
      }
      const examplePath = path.resolve(path.dirname(source), node.url);
      if (node.url.endsWith(".py") && path.dirname(examplePath) === path.dirname(checklist)) {
        const name = path.basename(examplePath);
        node.url = applyBase("/examples/" + name, base);
        const data: { hProperties?: Record<string, unknown> } | undefined = node.data;
        node.data = {
          ...data,
          hProperties: { ...data?.hProperties, download: name },
        };
        return;
      }
      const parsed = localMarkdownTarget(node.url);
      if (parsed) {
        const target = path.resolve(path.dirname(source), parsed.pathname);
        if (!isInside(root, target) || !fs.existsSync(target) || !fs.statSync(target).isFile()) {
          return;
        }
        const targetRoute = routeFor(target);
        node.url = `${applyBase(targetRoute, base)}${parsed.suffix}`;
        return;
      }
      const routeTarget = localRouteTarget(node.url);
      if (!routeTarget) {
        return;
      }
      const targetRoute = routeTarget.pathname.startsWith("/")
        ? normaliseRoute(routeTarget.pathname)
        : normaliseRoute(
            new URL(routeTarget.pathname, `https://miniproto.invalid${sourceRoute}`).pathname,
          );
      node.url = `${applyBase(targetRoute, base)}${routeTarget.suffix}`;
    });
  };

  function routeFor(filePath: string): string {
    const cached = routeCache.get(filePath);
    if (cached) {
      return cached;
    }
    const relative = path.relative(root, filePath).replaceAll("\\", "/");
    if (relative.startsWith("../") || relative === "..") {
      throw new Error(`Markdown source escapes the documentation root: ${filePath}`);
    }
    const contents = fs.readFileSync(filePath, "utf8");
    const slug = frontmatterSlug(contents);
    const route = slug ?? inferredRoute(relative);
    routeCache.set(filePath, route);
    return route;
  }
}

/** Preserve column context when a phone displays each row as a vertical list */
function labelColumns(table: MarkdownNode, article: boolean): void {
  const [header, ...rows] = table.children ?? [];
  const toText = (node: MarkdownNode): string =>
    node.value ?? node.children?.map(toText).join("") ?? "";
  const labels = header?.children?.map(toText) ?? [];
  if (!labels.length || labels.some((label) => !label.trim())) {
    return;
  }
  const attach = (node: MarkdownNode, props: Record<string, string>) => {
    const data: { hProperties?: Record<string, unknown> } | undefined = node.data;
    node.data = { ...data, hProperties: { ...data?.hProperties, ...props } };
  };
  attach(table, { role: "table", "data-stacked": "" });
  attach(header, { role: "row" });
  for (const cell of header.children ?? []) {
    attach(cell, { role: "columnheader", scope: "col" });
  }
  // Article tables use the same zero-based scale for every measurement with the same unit
  const measures: { cell: MarkdownNode; value: number; unit: string }[] = [];
  for (const row of rows) {
    attach(row, { role: "row" });
    row.children?.forEach((cell, i) => {
      if (labels[i]) {
        attach(cell, { role: "cell", "data-label": labels[i] });
      }
      if (!article || i === 0) {
        return;
      }
      const match = /^([\d,]+(?:\.\d+)?)\s*(ms|s|µs|ns|MiB|MiB\/s|%)?$/u.exec(toText(cell).trim());
      const unit = match?.[2] ?? (labels[i]?.endsWith(" MiB/s") ? "MiB/s" : "");
      if (match && unit) {
        measures.push({ cell, value: Number(match[1].replaceAll(",", "")), unit });
      }
    });
  }
  for (const samples of Map.groupBy(measures, (item) => item.unit).values()) {
    const max = Math.max(...samples.map((item) => item.value));
    if (samples.length < 2 || !Number.isFinite(max) || max <= 0) {
      continue;
    }
    for (const { cell, value } of samples) {
      attach(cell, {
        "data-measure": "",
        style: "--mp-fill:" + ((100 * value) / max).toFixed(2) + "%",
      });
    }
  }
}

/** Apply one normalized deployment base to an absolute documentation route. */
function applyBase(targetRoute: string, base: string): string {
  const normalized = normaliseRoute(base);
  return normalized === "/" ? targetRoute : `${normalized.slice(0, -1)}${targetRoute}`;
}

/** Return a local Markdown pathname plus any query/fragment suffix. */
function localMarkdownTarget(url: string): LocalTarget | undefined {
  if (/^(?:[a-z]+:|\/|#)/iu.test(url)) {
    return undefined;
  }
  const match = /^(?<pathname>[^?#]+\.md)(?<suffix>[?#].*)?$/iu.exec(url);
  return match?.groups
    ? { pathname: match.groups.pathname, suffix: match.groups.suffix ?? "" }
    : undefined;
}

/** Recognize a local route ending in a slash and retain its query/fragment suffix */
function localRouteTarget(url: string): LocalTarget | undefined {
  if (/^(?:[a-z]+:|\/\/|#)/iu.test(url)) {
    return undefined;
  }
  const match = /^(?<pathname>(?:\.{1,2}\/|\/)[^?#]*\/)(?<suffix>[?#].*)?$/u.exec(url);
  return match?.groups
    ? { pathname: match.groups.pathname, suffix: match.groups.suffix ?? "" }
    : undefined;
}

/** Read the explicit public slug from one Markdown frontmatter block. */
function frontmatterSlug(contents: string): string | undefined {
  const frontmatter = /^---\r?\n(?<body>[\s\S]*?)\r?\n---(?:\r?\n|$)/u.exec(contents)?.groups?.body;
  const value = frontmatter
    ? /^slug:\s*(?<slug>.+?)\s*$/mu.exec(frontmatter)?.groups?.slug
    : undefined;
  if (!value) {
    return undefined;
  }
  const unquoted = value.replace(/^(?<quote>['"])(?<content>.*)\k<quote>$/u, "$<content>");
  return normaliseRoute(unquoted);
}

/** Infer the public route for generated reference pages that do not carry explicit slugs. */
function inferredRoute(relativePath: string): string {
  const parsed = path.posix.parse(relativePath);
  const route = parsed.name === "index" ? `/${parsed.dir}/` : `/${parsed.dir}/${parsed.name}/`;
  return normaliseRoute(route);
}

/** Normalise one absolute site route without applying a deployment base. */
function normaliseRoute(route: string): string {
  const segments = route.split("/").filter(Boolean);
  return segments.length === 0 ? "/" : `/${segments.join("/")}/`;
}

/** Traverse a Markdown syntax tree without adding another runtime dependency. */
function visit(node: MarkdownNode, callback: (node: MarkdownNode) => void): void {
  if (!node || typeof node !== "object") {
    return;
  }
  callback(node);
  if (!Array.isArray(node.children)) {
    return;
  }
  for (const child of node.children) {
    visit(child, callback);
  }
}

/** Return whether a resolved target remains inside the canonical documentation root. */
function isInside(root: string, target: string): boolean {
  const relative = path.relative(root, target);
  return (
    relative !== "" &&
    relative !== ".." &&
    !relative.startsWith(`..${path.sep}`) &&
    !path.isAbsolute(relative)
  );
}

import { createHash } from "node:crypto";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { copyFile, mkdir, writeFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

import type { AstroIntegration } from "astro";
import { z } from "astro/zod";
import { fromMarkdown } from "mdast-util-from-markdown";
import { parse } from "yaml";

import markdown from "../scripts/markdown.js";
import { benchmarkTables } from "./benchmarks/markdown.ts";
import { buildDocumentationSidebar } from "./sidebar.ts";
import { cardRenderer, type Card } from "./social.ts";

const sharedCards = process.env.MINIPROTO_DOCS_CARDS === "shared";

type Page = Card & {
  file: string;
  body: string;
  slug: string;
  generated: boolean;
  date?: string;
  tags?: string[];
  order?: number;
};

const categories: Record<string, string> = {
  index: "Overview",
  start: "Getting started",
  guides: "Guides",
  concepts: "Concepts",
  project: "Project",
  codebase: "Codebase map",
  blog: "Inside miniproto",
  tutorial: "Bot tutorial",
  recipes: "Recipes",
  faq: "FAQ",
  benchmarks: "Benchmarks",
  reference: "API reference",
};
const metadataSchema = z.object({
  title: z.string(),
  description: z.string().optional(),
  slug: z.string().optional(),
  draft: z.boolean().optional(),
  generated: z.boolean().optional(),
  language: z.string().optional(),
  kind: z.string().optional(),
  qualified_name: z.string().optional(),
  date: z.string().optional(),
  tags: z.array(z.string()).optional(),
  order: z.number().optional(),
});
const groupName = (slug: string) => categories[slug.split("/")[0]] ?? "Documentation";

/** Read only published Markdown and mirror the collection's explicit slugs and index pages */
function inventory(root: string) {
  const dir = join(root, "../docs");
  const pages = new Map<string, Page>();
  const files = new Map<string, string>();
  for (const name of readdirSync(dir, { recursive: true, encoding: "utf8" }).toSorted()) {
    if (!name.endsWith(".md") || name === "THOUGHTS.md" || name === "404.md") {
      continue;
    }
    const file = join(dir, name);
    const input = readFileSync(file, "utf8");
    const header = /^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/u.exec(input);
    if (!header) {
      throw new Error("Missing documentation metadata in " + name);
    }
    const metadata = metadataSchema.parse(parse(header[1]));
    if (metadata.draft) {
      continue;
    }
    const slug =
      (metadata.slug ?? name.replaceAll("\\", "/").replace(/(?:\/index)?\.md$/u, "")).replace(
        /^\/|\/$/gu,
        "",
      ) || "index";
    if (!/^[\w-]+(?:\/[\w-]+)*$/u.test(slug) || pages.has(slug)) {
      throw new Error("Invalid or duplicate page path " + slug);
    }
    const route = slug === "index" ? "/" : "/" + slug + "/";
    const section =
      metadata.kind === "error" && metadata.qualified_name
        ? "Telegram RPC error " + metadata.qualified_name.split(":")[0]
        : metadata.language
          ? metadata.language + " reference"
          : groupName(slug);
    pages.set(slug, {
      file,
      slug,
      route,
      body: input.slice(header[0].length).trim(),
      title:
        metadata.title + (metadata.kind === "function" || metadata.kind === "method" ? "()" : ""),
      description: metadata.description ?? "",
      section,
      generated: !!metadata.generated,
      date: metadata.date,
      tags: metadata.tags,
      order: metadata.order,
    });
    files.set(file, slug);
  }
  const navigation = buildDocumentationSidebar({ docsRoot: dir });
  const ranks = new Map<string, number>();
  function rank(nodes: typeof navigation) {
    for (const node of nodes) {
      if ("items" in node) {
        rank(node.items);
      } else {
        ranks.set(node.link, ranks.size);
      }
    }
  }
  rank(navigation);
  ranks.set("/benchmarks/", ranks.size);
  ranks.set("/blog/", ranks.size);
  function position(page: Page) {
    // Place generated pages directly after their closest ancestor in the navigation
    let route = page.route;
    while (!ranks.has(route) && route.length > 1) {
      route = route.slice(0, route.lastIndexOf("/", route.length - 2) + 1);
    }
    return route === "/" && page.route !== "/" ? Infinity : ranks.get(route)!;
  }
  const positions = new Map([...pages.values()].map((page) => [page, position(page)]));
  const ordered = [...pages.values()].toSorted(
    (a, b) =>
      positions.get(a)! - positions.get(b)! ||
      Number(b.slug === "blog") - Number(a.slug === "blog") ||
      (b.date ?? "").localeCompare(a.date ?? "") ||
      (a.order ?? Infinity) - (b.order ?? Infinity) ||
      a.slug.localeCompare(b.slug, "en"),
  );
  return { pages, files, ordered, examples: resolve(root, "../examples") };
}

/** Edit only the destination span of real Markdown links, preserving source code and table formatting */
function asMarkdown(page: Page, index: ReturnType<typeof inventory>, base: URL, example: string) {
  const { slug, file, route, body } = page;
  const changes: { start: number; end: number; value: string }[] = [];
  const here = new URL(route.slice(1), base);
  const tree = fromMarkdown(body);
  function visit(node: typeof tree | (typeof tree.children)[number]) {
    if (node.type === "html" && node.value.trim() === "<!-- include checklist_bot.py -->") {
      changes.push({
        start: node.position!.start.offset!,
        end: node.position!.end.offset!,
        value: "```python\n" + example.trimEnd() + "\n```",
      });
    }
    if ("children" in node) {
      for (const child of node.children) {
        visit(child);
      }
    }
    if (node.type !== "link" && node.type !== "definition" && node.type !== "image") {
      return;
    }
    if (!node.url || /^(?:#|\/\/|[a-z][\w+.-]*:)/iu.test(node.url)) {
      return;
    }
    const start = node.position!.start.offset!;
    const end = node.position!.end.offset!;
    const span = body.slice(start, end);
    const offset = span.lastIndexOf(node.url);
    if (offset < 0) {
      return;
    }
    const [path] = node.url.split(/[?#]/u);
    const linked = path?.endsWith(".md")
      ? index.files.get(resolve(dirname(file), path))
      : undefined;
    const url = new URL(node.url, here);
    const local = path?.startsWith("/") ? path : url.pathname.slice(base.pathname.length);
    const target = linked ?? local?.replace(/^\/|\/$/gu, "");
    if (target && index.pages.has(target)) {
      url.pathname = base.pathname + target + ".md";
    } else if (path?.endsWith(".py") && dirname(resolve(dirname(file), path)) === index.examples) {
      url.pathname = base.pathname + "examples/" + path.split("/").pop();
    } else if (path?.startsWith("/")) {
      url.pathname = base.pathname + path.slice(1);
    }
    changes.push({ start: start + offset, end: start + offset + node.url.length, value: url.href });
  }
  visit(tree);
  const fragments: string[] = [];
  let previous = 0;
  for (const item of changes) {
    fragments.push(body.slice(previous, item.start), item.value);
    previous = item.end;
  }
  fragments.push(body.slice(previous));
  const result = fragments.join("") + (slug === "benchmarks" ? "\n\n" + benchmarkTables() : "");
  const meta = page.date ? page.date + " · " + page.tags?.join(", ") + "\n\n" : "";
  const summary = slug === "index" || slug === "blog" ? page.description + "\n\n" : "";
  return "# " + page.title + "\n\nSource: " + here.href + "\n\n" + meta + summary + result + "\n";
}

function publicationsFor(root: string, base: URL) {
  const index = inventory(root);
  const example = readFileSync(join(root, "../examples/checklist_bot.py"), "utf8");
  const pages = index.ordered;
  const text = (page: Page) => asMarkdown(page, index, base, example);
  function list(full: boolean) {
    if (full) {
      return pages.map(text).join("\n---\n\n");
    }
    const sections = new Map<string, string[]>();
    for (const page of pages) {
      if (
        page.generated &&
        ![
          "reference/python/miniproto",
          "reference/rust/miniproto-native",
          "reference/telegram",
          "reference/telegram/functions",
          "reference/telegram/types",
          "reference/telegram/errors",
        ].includes(page.slug)
      ) {
        continue;
      }
      const title = page.generated ? "API reference" : groupName(page.slug);
      const rows = sections.get(title) ?? [];
      rows.push(
        "- [" +
          page.title +
          "](" +
          new URL(page.slug + ".md", base).href +
          "): " +
          page.description,
      );
      sections.set(title, rows);
    }
    const header =
      "# miniproto\n\n> " +
      index.pages.get("index")!.description +
      "\n\n[Full documentation](" +
      new URL("llms-full.txt", base).href +
      ") includes all generated API pages. Append `.md` to a page path without its trailing slash, or use `index.md` for the homepage.";
    return (
      [
        header,
        ...Array.from(sections, ([label, rows]) => "## " + label + "\n\n" + rows.join("\n")),
      ].join("\n\n") + "\n"
    );
  }
  const robots = "User-agent: *\nAllow: /\nSitemap: " + new URL("sitemap.xml", base).href + "\n";
  return { index, text, list, robots, origin: base.origin };
}

/** Emit sidecar files outside the HTML renderer so they never enter search or the HTML sitemap */
export function publications(site: string, base: string): AstroIntegration {
  const published = new URL(base.replace(/\/?$/u, "/"), site);
  let root: string;
  return {
    name: "miniproto-publications",
    hooks: {
      "astro:config:done": ({ config }) => {
        root = fileURLToPath(config.root);
      },
      "astro:build:done": async ({ dir, logger }) => {
        const output = fileURLToPath(dir);
        const { index, text, list, robots } = publicationsFor(root, published);
        const workers = sharedCards ? undefined : await cachedRenderer(root, published.host);
        const queue = index.pages.values();
        const worker = async () => {
          const save = workers?.();
          for (const page of queue) {
            const folder = join(output, page.route);
            if (!existsSync(join(folder, "index.html"))) {
              throw new Error("Missing public HTML for " + page.slug);
            }
            await writeFile(join(output, page.slug + ".md"), text(page));
            if (save) {
              await save(page, folder);
            }
          }
        };
        await Promise.all(Array.from({ length: 4 }, worker));
        const bundle = index.ordered
          .map((page) => readFileSync(join(output, page.slug + ".md"), "utf8"))
          .join("\n---\n\n");
        await Promise.all([
          writeFile(join(output, "llms.txt"), list(false)),
          writeFile(join(output, "llms-full.txt"), bundle),
          writeFile(join(output, "robots.txt"), robots),
          copyFile(
            join(
              output,
              existsSync(join(output, "sitemap-1.xml")) ? "sitemap-index.xml" : "sitemap-0.xml",
            ),
            join(output, "sitemap.xml"),
          ),
        ]);
        logger.info(
          "Generated Markdown for " +
            index.pages.size +
            " pages with " +
            (sharedCards ? "one shared social card" : "individual social cards"),
        );
      },
      "astro:server:setup": ({ server }) => {
        let docs: ReturnType<typeof publicationsFor> | undefined;
        const reset = (path: string) => {
          if (path.endsWith(".md") || path.endsWith("checklist_bot.py")) {
            docs = undefined;
          }
        };
        server.watcher.on("change", reset).on("add", reset).on("unlink", reset);
        let renderer: ReturnType<typeof cardRenderer> | undefined;
        server.middlewares.use((req, res, next) => {
          void (async () => {
            try {
              const protocol = server.config.server.https ? "https:" : "http:";
              const url = new URL(
                published.pathname,
                protocol + "//" + (req.headers.host ?? "localhost"),
              );
              const request = new URL(req.url ?? "/", url);
              if (!request.pathname.startsWith(url.pathname)) {
                next();
                return;
              }
              const path = request.pathname.slice(url.pathname.length);
              const wanted = markdown.target("/" + path, req.headers.accept);
              if (
                !wanted &&
                !/^(?:llms(?:-full)?\.txt|robots\.txt|sitemap\.xml|(?:[\w-]+\/)*og\.jpg|[\w/-]+\.md)$/u.test(
                  path,
                )
              ) {
                next();
                return;
              }
              if (docs?.origin !== url.origin) {
                docs = publicationsFor(root, url);
                renderer = undefined;
              }
              const card = path.endsWith("og.jpg");
              const slug = wanted
                ? wanted.slice(1, -3)
                : card
                  ? path.slice(0, -6).replace(/\/$/u, "") || "index"
                  : path.slice(0, -3);
              const page = docs.index.pages.get(slug);
              if (page && wanted) {
                res.writeHead(307, {
                  Location: url.pathname + wanted.slice(1) + request.search,
                  Vary: "Accept",
                  "Cache-Control": "private, no-store",
                });
                res.end();
                return;
              }
              let value: string | Buffer;
              let type = "text/plain; charset=utf-8";
              if (path === "robots.txt") {
                value = docs.robots;
              } else if (path === "sitemap.xml") {
                type = "application/xml";
                value =
                  '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
                  Array.from(
                    docs.index.pages.values(),
                    (p) => "<url><loc>" + new URL(p.route.slice(1), url).href + "</loc></url>",
                  ).join("") +
                  "</urlset>";
              } else if (path === "llms.txt" || path === "llms-full.txt") {
                value = docs.list(path === "llms-full.txt");
              } else if (!page || (card && sharedCards)) {
                next();
                return;
              } else if (card) {
                type = "image/jpeg";
                renderer ??= cardRenderer(root, url.host);
                value = await (await renderer)()(page);
              } else {
                type = "text/markdown; charset=utf-8";
                value = docs.text(page);
              }
              res.writeHead(200, { "Content-Type": type });
              res.end(value);
            } catch (error) {
              next(error);
            }
          })();
        });
      },
    },
  };
}

/** Load the renderer and its fonts only for the main site */
async function cachedRenderer(root: string, host: string) {
  const cache = join(root, "node_modules/.cache/miniproto-social");
  const design = createHash("sha256").update(host);
  for (const path of [
    "src/social.ts",
    "src/assets/brand/logo-dark.svg",
    "node_modules/@fontsource-variable/geist/files/geist-latin-wght-normal.woff2",
    "node_modules/@fontsource-variable/geist-mono/files/geist-mono-latin-wght-normal.woff2",
  ]) {
    design.update(readFileSync(join(root, path)));
  }
  const fingerprint = design.digest("hex");
  await mkdir(cache, { recursive: true });
  const makeWorker = await cardRenderer(root, host);
  return () => {
    const render = makeWorker();
    return async (page: Page, folder: string) => {
      const key = createHash("sha256")
        .update(
          JSON.stringify([fingerprint, page.route, page.title, page.description, page.section]),
        )
        .digest("hex");
      const cached = join(cache, key + ".jpg");
      if (!existsSync(cached)) {
        await writeFile(cached, await render(page));
      }
      await copyFile(cached, join(folder, "og.jpg"));
    };
  };
}

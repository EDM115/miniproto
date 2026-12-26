import type { APIRoute } from "astro";

import manifest from "../../../../docs/reference/manifest.json";

type Branch = [string, string][];

/** Load descendants once on demand instead of duplicating thousands of links in each HTML page */
export const GET: APIRoute = () => {
  const routes = new Set(manifest.pages.map((p) => p.route));
  const groups: Record<string, Branch> = {};
  for (const { route, kind, qualified_name: name, language } of manifest.pages) {
    if (!name || !route) {
      continue;
    }
    let parent = route.slice(0, route.lastIndexOf("/", route.length - 2) + 1);
    while (parent.length > 1 && !routes.has(parent)) {
      parent = parent.slice(0, parent.lastIndexOf("/", parent.length - 2) + 1);
    }
    if (parent.length <= 1 || parent === "/reference/telegram/") {
      continue;
    }
    const label =
      kind === "error"
        ? name.split(":").slice(1).join(":")
        : kind === "file"
          ? name.split("/").pop()!
          : language === "telegram" && kind === "index" && route.includes("/types/results/")
            ? name.replace(/^telegram\.types\.result\./u, "")
            : name.split(/\.|::/u).pop()!;
    const title =
      route === "/reference/telegram/types/results/"
        ? "Result types"
        : label + (kind === "function" || kind === "method" ? "()" : "");
    (groups[parent] ??= []).push([title, route]);
  }
  for (const children of Object.values(groups)) {
    children.sort(([a], [b]) => a.localeCompare(b, "en", { numeric: true }));
  }
  return Response.json(groups);
};

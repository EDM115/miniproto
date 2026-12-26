import rss from "@astrojs/rss";
import type { APIRoute } from "astro";

import { stories } from "../../blog";

/** Publish a feed of article summaries in the same order as the HTML index */
export const GET: APIRoute = async ({ site, url }) => {
  const root = new URL(import.meta.env.BASE_URL, import.meta.env.DEV ? url : site);
  return rss({
    title: "Inside miniproto",
    description: "Engineering notes on Telegram clients, Python and Rust.",
    site: new URL("blog/", root),
    items: (await stories()).map(({ id, data }) => ({
      title: data.title,
      description: data.description,
      link: new URL(id + "/", root).href,
      pubDate: data.date ? new Date(data.date) : undefined,
      categories: data.tags,
    })),
  });
};

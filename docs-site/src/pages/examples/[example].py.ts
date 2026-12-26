import type { APIRoute, GetStaticPaths } from "astro";

/** Limit public downloads to the runnable scripts described on the recipes page */
export const getStaticPaths = (() => {
  const scripts = import.meta.glob<string>("../../../../examples/*.py", {
    query: "?raw",
    import: "default",
    eager: true,
  });
  return ["saved_links", "release_notifier", "status_bot", "media_archive"].map((example) => {
    const source = scripts["../../../../examples/" + example + ".py"];
    if (!source) {
      throw new Error("Missing example: " + example);
    }
    return { params: { example }, props: { source } };
  });
}) satisfies GetStaticPaths;

export const GET: APIRoute = ({ props }) =>
  new Response(props.source, {
    headers: { "Content-Type": "text/plain; charset=utf-8" },
  });

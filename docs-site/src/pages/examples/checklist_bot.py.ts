import type { APIRoute } from "astro";

import source from "../../../../examples/checklist_bot.py?raw";

/** Serve the tested example as a standalone file on any static host */
export const GET: APIRoute = () =>
  new Response(source, {
    headers: { "Content-Type": "text/plain; charset=utf-8" },
  });

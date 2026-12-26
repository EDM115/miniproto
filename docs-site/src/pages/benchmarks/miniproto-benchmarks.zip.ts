import { readFileSync, realpathSync } from "node:fs";
import { resolve, sep } from "node:path";

import type { APIRoute } from "astro";
import { zipSync } from "fflate";

import files from "../../../../examples/benchmarks/files.json";
import license from "../../../../LICENSE?raw";

/** Build the download from the same source list the local benchmark runner uses */
export const GET: APIRoute = () => {
  const root = realpathSync(resolve("../examples/benchmarks"));
  const entries: Record<string, Uint8Array> = { LICENSE: Buffer.from(license) };
  for (const name of files) {
    const path = resolve(root, name);
    if (
      !/^[\w.-]+(?:\/[\w.-]+)*$/u.test(name) ||
      name.split("/").includes("..") ||
      !path.startsWith(root + sep) ||
      realpathSync(path) !== path ||
      name in entries
    ) {
      throw new Error("Invalid benchmark source: " + name);
    }
    entries[name] = readFileSync(path);
  }
  const bytes = zipSync(
    { "miniproto-benchmarks": entries },
    { level: 9, mtime: new Date(2000, 0, 1) },
  );
  return new Response(bytes.slice().buffer, {
    headers: {
      "Content-Type": "application/zip",
      "Content-Disposition": 'attachment; filename="miniproto-benchmarks.zip"',
    },
  });
};

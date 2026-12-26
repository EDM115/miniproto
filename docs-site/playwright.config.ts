import { defineConfig } from "@playwright/test";

const requestedBase = process.env.MINIPROTO_DOCS_BASE ?? "/";
const base = requestedBase === "/" ? "/" : `/${requestedBase.replace(/^\/+|\/+$/g, "")}/`;
const publishedPort = process.env.MINIPROTO_DOCS_TEST_PORT;
if (
  publishedPort !== undefined &&
  (!/^[1-9]\d{0,4}$/u.test(publishedPort) || Number(publishedPort) > 65535)
) {
  throw new Error("MINIPROTO_DOCS_TEST_PORT must be a local port from 1 to 65535");
}
const origin = `http://127.0.0.1:${publishedPort ?? 4321}`;

export default defineConfig({
  testDir: "./tests",
  timeout: 45_000,
  expect: { timeout: 10_000 },
  fullyParallel: false,
  forbidOnly: Boolean(process.env.CI),
  retries: process.env.CI ? 1 : 0,
  reporter: process.env.CI
    ? [["line"], ["html", { open: "never", outputFolder: ".playwright-report" }]]
    : "line",
  use: {
    baseURL: `${origin}${base}`,
    channel: "chrome",
    trace: "retain-on-failure",
    screenshot: "only-on-failure",
  },
  webServer: publishedPort
    ? undefined
    : {
        env: {
          MINIPROTO_DOCS_SITE: process.env.MINIPROTO_DOCS_SITE ?? "https://miniproto.edm115.dev",
        },
        command: "pnpm exec jiti scripts/serve-static.ts --host 127.0.0.1 --port 4321",
        url: `${origin}${base}`,
        reuseExistingServer: false,
        timeout: 120_000,
      },
});

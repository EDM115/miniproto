import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

import { expect, test } from "@playwright/test";
import { unzipSync } from "fflate";

import benchmarkFiles from "../../examples/benchmarks/files.json" with { type: "json" };

const REQUIRED_FILTERS = ["kind", "language", "layer", "module", "namespace", "python_visible"];
const REQUESTED_BASE = process.env.MINIPROTO_DOCS_BASE ?? "/";
const PUBLIC_BASE = REQUESTED_BASE === "/" ? "/" : `/${REQUESTED_BASE.replace(/^\/+|\/+$/g, "")}/`;
const PUBLIC_SITE = process.env.MINIPROTO_DOCS_SITE ?? "https://miniproto.edm115.dev";
const sitePath = (route: string) => `${PUBLIC_BASE}${route.replace(/^\/+/, "")}`;
const siteUrl = (route: string) => new URL(sitePath(route), PUBLIC_SITE).href;
const SHARED_CARDS = process.env.MINIPROTO_DOCS_CARDS === "shared";
const socialPath = (route: string) => (SHARED_CARDS ? "social-card.png" : route + "og.jpg");
const DOCS_ROOT = fileURLToPath(new URL("../../docs/", import.meta.url));

type PagefindData = {
  meta?: { title?: string };
  url?: string;
  filters?: Record<string, string[]>;
};

type PagefindEntry = {
  data: () => Promise<PagefindData>;
};

declare global {
  interface Window {
    runMiniprotoDeferredIdleCallbacks: () => void;
  }
}

test("homepage explains the product", async ({ page }) => {
  await page.goto("./");

  await expect(page.getByRole("heading", { level: 1 })).toContainText(/MTProto/i);
  await expect(page.getByRole("link", { name: /five-minute quickstart/i })).toBeVisible();
  await expect(page.getByRole("link", { name: /browse the raw api/i })).toBeVisible();
  await expect(page.locator('link[rel="sitemap"]')).toHaveAttribute(
    "href",
    sitePath("sitemap.xml"),
  );
  await expect(page.locator('meta[property="og:image"]')).toHaveAttribute(
    "content",
    siteUrl(socialPath("")),
  );
  await expect(page.locator('meta[name="twitter:image"]')).toHaveAttribute(
    "content",
    siteUrl(socialPath("")),
  );
  const pythonReferencePath = await page
    .getByRole("link", { name: /Python reference/i })
    .evaluate((link) => new URL(link.getAttribute("href") ?? "", document.baseURI).pathname);
  const rustReferencePath = await page
    .getByRole("link", { name: /Rust reference/i })
    .evaluate((link) => new URL(link.getAttribute("href") ?? "", document.baseURI).pathname);
  expect(pythonReferencePath).toBe(sitePath("reference/python/miniproto/"));
  expect(rustReferencePath).toBe(sitePath("reference/rust/miniproto-native/"));

  const escapingInternalLinks = await page.locator("a[href]").evaluateAll(
    (anchors, base) =>
      anchors.flatMap((anchor) => {
        const url = new URL(anchor.getAttribute("href") ?? "", document.baseURI);
        return url.origin === window.location.origin && !url.pathname.startsWith(base)
          ? [url.pathname]
          : [];
      }),
    PUBLIC_BASE,
  );
  expect(escapingInternalLinks).toEqual([]);

  const overflow = await page.evaluate(
    () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
  );
  expect(overflow).toBeLessThanOrEqual(1);
});

test("the local preview, tutorial and standalone Python download work together", async ({
  page,
}) => {
  await page.goto("./");
  await expect(page.getByRole("region", { name: /checklist bot example/i })).toHaveCount(0);
  await page.getByRole("link", { name: "Build a bot", exact: true }).click();
  const preview = page.getByRole("region", { name: /checklist bot example/i });
  const first = preview.getByRole("button", { name: /Buy tea/ });
  const second = preview.getByRole("button", { name: /Call Sam/ });
  await first.focus();
  await page.keyboard.press("Enter");
  await expect(first).toBeHidden();
  await expect(second).toBeFocused();
  await expect(preview.getByRole("listitem")).toHaveCount(1);
  await page.keyboard.press("Space");
  await expect(preview.getByRole("status")).toContainText(/all done/i);
  await expect(preview.getByRole("button", { name: /reset/i })).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(first).toBeFocused();
  await expect(second).toBeVisible();
  await expect(page).toHaveURL(new RegExp(escapeRegex(sitePath("tutorial/")) + "$", "u"));
  const downloadEvent = page.waitForEvent("download");
  await page
    .getByRole("main")
    .getByRole("link", { name: /download checklist_bot.py/i })
    .click();
  const file = await downloadEvent;
  expect(file.suggestedFilename()).toBe("checklist_bot.py");
  const source = readFileSync(join(DOCS_ROOT, "../examples/checklist_bot.py"), "utf8");
  expect(readFileSync(await file.path(), "utf8")).toBe(source);
  await page.locator("main a[rel=next]").click();
  for (const lesson of [
    "run-locally",
    "connect",
    "commands",
    "storage",
    "buttons",
    "export",
    "testing",
    "deploy",
    "source",
  ]) {
    await expect(page).toHaveURL(
      new RegExp(escapeRegex(sitePath("tutorial/" + lesson + "/")) + "$", "u"),
    );
    await expect(page.getByRole("heading", { level: 1 })).toHaveCount(1);
    if (lesson !== "source") {
      await page.locator("main a[rel=next]").click();
    }
  }
  const example = page.locator("main pre code").last();
  await expect(example).toBeVisible();
  await expect(page.locator("main a[rel=next]")).toHaveCount(0);
});

test("the homepage skip link and narrow navigation work from the keyboard", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 720 });
  await page.goto("./");
  await page.keyboard.press("Tab");
  const skip = page.getByRole("link", { name: /skip to content/i });
  await expect(skip).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.getByRole("heading", { level: 1 })).toBeFocused();
  const button = page.getByRole("button", { name: "Documentation menu" });
  await button.focus();
  await page.keyboard.press("Enter");
  const menu = page.getByRole("navigation", { name: "Quick links" });
  await expect(menu).toBeVisible();
  await page.keyboard.press("Tab");
  await expect(menu.getByRole("link", { name: "Start" })).toBeFocused();
  await page.keyboard.press("Escape");
  await expect(menu).toBeHidden();
  await expect(button).toBeFocused();
  await button.click();
  await menu.getByRole("link", { name: "Guides" }).click();
  await expect(page).toHaveURL(new RegExp(escapeRegex(sitePath("guides/")) + "$", "u"));
});

test("the full-width mobile menu keeps every section above its preferences", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  let previous: string[] | undefined;
  for (const url of [
    "./",
    "./start/",
    "./blog/",
    "./benchmarks/",
    "./reference/python/miniproto/",
  ]) {
    await page.goto(url);
    await page.getByRole("button", { name: "Documentation menu" }).click();
    const menu = page.locator("#mp-menu");
    await expect(menu).toBeVisible();
    const bounds = await menu.boundingBox();
    expect(bounds?.width).toBe(390);
    const paths = await menu
      .locator("ul.top-level > li > a:visible")
      .evaluateAll((anchors) => anchors.map((a) => a.getAttribute("href")!));
    expect(paths).toEqual(
      expect.arrayContaining(
        ["start/", "tutorial/", "guides/", "reference/", "blog/", "benchmarks/", "project/"].map(
          sitePath,
        ),
      ),
    );
    if (previous) {
      expect(paths).toEqual(previous);
    }
    previous = paths;
    const link = menu.getByRole("link", { name: "Benchmarks", exact: true });
    const theme = menu.getByRole("combobox");
    expect((await link.boundingBox())!.y).toBeLessThan((await theme.boundingBox())!.y);
    await page.keyboard.press("Escape");
    await expect(menu).toBeHidden();
  }
});

test("the tutorial remains readable without JavaScript", async ({ browser, baseURL }) => {
  const context = await browser.newContext({ javaScriptEnabled: false, baseURL });
  try {
    const page = await context.newPage();
    await page.goto("./");
    await expect(page.getByRole("region", { name: /checklist bot example/i })).toHaveCount(0);
    await page.getByRole("link", { name: "Build a bot", exact: true }).click();
    const preview = page.getByRole("region", { name: /checklist bot example/i });
    await expect(preview.getByRole("listitem")).toHaveCount(2);
    await expect(preview.getByRole("button")).toHaveCount(0);
    await page.locator("main a[rel=next]").click();
    await expect(page.locator("main pre").first()).toBeVisible();
  } finally {
    await context.close();
  }
});

test("narrow pages keep code and tables within the reading column", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 760 });
  for (const route of [
    "",
    "tutorial/",
    "benchmarks/",
    "blog/",
    "blog/raw-shards/",
    "tutorial/buttons/",
    "tutorial/source/",
    "concepts/protocol-coverage/",
    "reference/python/miniproto/client/client/send-file/",
  ]) {
    const response = await page.goto(sitePath(route));
    expect(response?.ok(), route).toBe(true);
    await page.evaluate(() => document.fonts.ready);
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
    );
    expect(overflow, route).toBeLessThanOrEqual(1);
  }
});

test("source-friendly Markdown links resolve to portable site routes", async ({ page }) => {
  await page.goto(sitePath("concepts/architecture"));
  await page.getByRole("link", { name: "transport reliability" }).click();
  await expect(page).toHaveURL(
    new RegExp(`${escapeRegex(sitePath("concepts/transport-reliability/"))}$`, "u"),
  );

  await page.goto(sitePath("reference/rust/miniproto-native"));
  await page.getByRole("link", { name: "crypto" }).first().click();
  await expect(page).toHaveURL(
    new RegExp(`${escapeRegex(sitePath("reference/rust/miniproto-native/crypto/"))}$`, "u"),
  );

  await page.goto(sitePath("reference/telegram/"));
  const telegramFunctions = page
    .getByRole("main")
    .getByRole("link", { name: "Functions", exact: true });
  const telegramFunctionsPath = await telegramFunctions.evaluate(
    (link) => new URL(link.getAttribute("href") ?? "", document.baseURI).pathname,
  );
  expect(telegramFunctionsPath).toBe(sitePath("reference/telegram/functions/"));
  await telegramFunctions.click();
  await expect(page).toHaveURL(
    new RegExp(`${escapeRegex(sitePath("reference/telegram/functions/"))}$`, "u"),
  );
});

test("nested documentation links and the handwritten sidebar remain complete without a trailing slash", async ({
  page,
  baseURL,
}) => {
  const entry = new URL(sitePath("start?next=%2Ftutorial%2F&step=1"), baseURL);
  await page.goto(entry.href);
  const arrived = new URL(page.url());
  expect(arrived.origin).toBe(entry.origin);
  expect(arrived.search).toBe(entry.search);
  expect([entry.pathname, entry.pathname + "/"]).toContain(arrived.pathname);
  await page.getByRole("link", { name: "Installation", exact: true }).first().click();
  await expect(page).toHaveURL(new RegExp(`${escapeRegex(sitePath("start/installation/"))}$`, "u"));

  await page.goto(sitePath("start/quickstart/"));
  const sidebar = page.locator('nav[aria-label="Main"]');
  await expect(sidebar.getByRole("link", { name: "Installation", exact: true })).toBeVisible();
  await expect(
    sidebar.getByRole("link", { name: "Five-Minute Quickstart", exact: true }),
  ).toBeVisible();
  await expect(sidebar.getByRole("link", { name: "First Raw Call", exact: true })).toBeVisible();

  const actualPaths = await sidebar.locator("ul.top-level a[href]").evaluateAll((anchors) =>
    anchors.flatMap((anchor) => {
      const url = new URL(anchor.getAttribute("href") ?? "", document.baseURI);
      return url.origin === window.location.origin ? [url.pathname] : [];
    }),
  );
  const expectedPaths = [
    ...authoredSidebarRoutes(),
    "/",
    "/reference/",
    "/reference/python/miniproto/",
    "/reference/rust/miniproto-native/",
    "/reference/telegram/",
    "/reference/telegram/functions/",
    "/reference/telegram/types/",
    "/reference/telegram/errors/",
  ].map(sitePath);
  expect([...new Set(actualPaths)]).toEqual(expect.arrayContaining(expectedPaths));

  const groupLabels = (await sidebar.locator(".branch > a").allTextContents()).map((label) =>
    label.trim(),
  );
  expect(groupLabels).toEqual(
    expect.arrayContaining([
      "Start",
      "Tutorial",
      "Guides",
      "Concepts",
      "Recipes",
      "Project",
      "Codebase map",
      "Reference",
      "Telegram raw API",
    ]),
  );
});

test("a nested missing page can return to the docs and stays out of search", async ({ page }) => {
  const response = await page.goto(sitePath("missing/nested/page/"));
  expect(response?.status()).toBe(404);
  await expect(page.locator("[data-pagefind-body]")).toHaveCount(0);
  await page.getByRole("link", { name: "Return to the documentation" }).click();
  await expect(page).toHaveURL(new RegExp(`${escapeRegex(sitePath(""))}$`, "u"));
});

test("reference pages have one title and link to documented annotation types", async ({ page }) => {
  await page.goto(sitePath("reference/python/miniproto/client/client/send-message/"));
  await expect(page.getByRole("heading", { level: 1 })).toHaveCount(1);
  await expect(page.locator("[data-pagefind-body]")).toHaveCount(1);
  await expect(
    page.locator("main").getByRole("link", { name: "Peer", exact: true }).first(),
  ).toHaveAttribute("href", sitePath("reference/python/miniproto/types/peer/"));
  await expect(page.locator("main").getByText("**kwargs", { exact: true })).toBeVisible();
});

test("reference links and disclosure buttons work independently for all three APIs", async ({
  page,
}) => {
  const menu = page.getByRole("navigation", { name: "Main", exact: true });
  for (const [root, parent, child] of [
    ["python/miniproto/", "client/", "client/"],
    ["rust/miniproto-native/", "crypto/", "aes-256-cbc-decrypt/"],
    ["telegram/types/", "results/", "account-authorization-form/"],
  ]) {
    const base = sitePath("reference/" + root);
    const target = base + parent;
    await page.goto(base);
    const parentLink = menu.locator('a[href="' + target + '"]');
    const toggle = menu.locator('details[data-section="' + target + '"] > summary');
    await expect(parentLink).toBeVisible();
    await toggle.click();
    expect(new URL(page.url()).pathname).toBe(base);
    await expect(toggle.locator("..")).toHaveJSProperty("open", true);
    await parentLink.click();
    await expect(page).toHaveURL(new RegExp(escapeRegex(target) + "$", "u"));
    await expect(parentLink).toHaveAttribute("aria-current", "page");
    await page.goto(target + child);
    const current = menu.locator('a[aria-current="page"]');
    await expect(current).toHaveAttribute("href", target + child);
    await expect(current).toBeVisible();
    await toggle.click();
    await expect(current).toBeHidden();
    await expect(parentLink).toBeVisible();
  }
});

test("consolidated guides preserve published routes", async ({ page }) => {
  await page.goto(sitePath("concepts/session-update-state/"));
  await expect(page).toHaveURL(new RegExp(`${escapeRegex(sitePath("guides/updates/"))}$`, "u"));
});

test("Pagefind indexes every reference language, parameter terms, prose and filters", async ({
  page,
}) => {
  await page.goto("./");

  const search = await page.evaluate(async (requiredFilters) => {
    const bundleUrl = new URL("pagefind/pagefind.js", document.baseURI).href;
    const pagefind = await import(bundleUrl);
    const filters = await pagefind.filters();
    const terms = [
      "messages.sendMessage",
      "quick_reply_shortcut_id",
      "upload.getFileHashes",
      "iter_download",
      "TransportCodec",
      "InputPeer",
      "miniproto._native.TransportCodec",
      "reconnect",
    ];
    const results: Record<
      string,
      Array<{ title: string; url: string; filters: Record<string, string[]> }>
    > = {};
    for (const term of terms) {
      const response = await pagefind.search(term);
      results[term] = await Promise.all(
        response.results.slice(0, 12).map(async (entry: PagefindEntry) => {
          const data = await entry.data();
          return {
            title: data.meta?.title ?? "",
            url: data.url ?? "",
            filters: data.filters ?? {},
          };
        }),
      );
    }
    const telegramResponse = await pagefind.search("send", {
      filters: { language: "telegram" },
    });
    const telegramResults = await Promise.all(
      telegramResponse.results.slice(0, 12).map(async (entry: PagefindEntry) => {
        const data = await entry.data();
        return data.filters?.language ?? [];
      }),
    );
    return {
      filterNames: Object.keys(filters),
      requiredFilters,
      results,
      telegramResults,
    };
  }, REQUIRED_FILTERS);

  expect(search.filterNames).toEqual(expect.arrayContaining(REQUIRED_FILTERS));
  expect(
    search.results["messages.sendMessage"].some((result) =>
      /send.?message/i.test(`${result.title} ${result.url}`),
    ),
    JSON.stringify(search.results["messages.sendMessage"]),
  ).toBeTruthy();
  expect(
    search.results.quick_reply_shortcut_id.some((result) =>
      result.filters.kind?.includes("function"),
    ),
    JSON.stringify(search.results.quick_reply_shortcut_id),
  ).toBeTruthy();
  expect(
    search.results["upload.getFileHashes"].some((result) =>
      /get.?file.?hashes/i.test(`${result.title} ${result.url}`),
    ),
  ).toBeTruthy();
  expect(
    search.results.iter_download.some((result) =>
      /iter.?download/i.test(`${result.title} ${result.url}`),
    ),
  ).toBeTruthy();
  expect(
    search.results.TransportCodec.some((result) =>
      /transport.?codec/i.test(`${result.title} ${result.url}`),
    ),
  ).toBeTruthy();
  expect(
    search.results.InputPeer.some((result) => /input.?peer/i.test(`${result.title} ${result.url}`)),
  ).toBeTruthy();
  expect(
    search.results["miniproto._native.TransportCodec"].some((result) =>
      /transport.?codec/i.test(`${result.title} ${result.url}`),
    ),
  ).toBeTruthy();
  expect(
    search.results.reconnect.some((result) => /transport|sender|client|reconnect/.test(result.url)),
    JSON.stringify(search.results.reconnect),
  ).toBeTruthy();
  expect(search.telegramResults.length).toBeGreaterThan(0);
  expect(search.telegramResults.every((values) => values.includes("telegram"))).toBeTruthy();
});

test("search focuses a Pagefind input that initializes after keyboard opening", async ({
  page,
}) => {
  await page.addInitScript(() => {
    const callbacks: IdleRequestCallback[] = [];
    window.requestIdleCallback = (callback) => {
      callbacks.push(callback);
      return callbacks.length;
    };
    window.runMiniprotoDeferredIdleCallbacks = () => {
      const deadline: IdleDeadline = { didTimeout: false, timeRemaining: () => 50 };
      for (const callback of callbacks.splice(0)) {
        callback(deadline);
      }
    };
  });
  await page.goto("./");

  await page.keyboard.press("Control+k");
  const dialog = page.getByRole("dialog", { name: /search/i });
  await expect(dialog).toBeVisible();
  const searchbox = dialog.locator("input.pagefind-ui__search-input");
  await expect(searchbox).toHaveCount(0);
  await page.evaluate(() => {
    window.runMiniprotoDeferredIdleCallbacks();
  });
  await expect(searchbox).toBeFocused();

  await page.keyboard.press("Escape");
  await expect(dialog).toBeHidden();
});

test("search remains keyboard accessible and exposes reference facets", async ({ page }) => {
  await page.goto("./");

  const searchbox = page.locator("input.pagefind-ui__search-input");
  await expect(searchbox).toBeAttached();
  await page.keyboard.press("Control+k");
  const dialog = page.getByRole("dialog", { name: /search/i });
  await expect(dialog).toBeVisible();
  await expect(searchbox).toBeFocused();
  await searchbox.fill("messages.sendMessage");
  await expect(dialog.getByRole("link", { name: /send.?message/i }).first()).toBeVisible();
  await expect(dialog.getByText(/language/i).first()).toBeVisible();

  await page.keyboard.press("Escape");
  await expect(dialog).toBeHidden();
});

test("the reading experience remains usable on a narrow viewport and in both themes", async ({
  page,
}) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("./guides/session-security/");
  await expect(page.getByRole("heading", { level: 1 })).toBeVisible();

  for (const theme of ["dark", "light"]) {
    await page.evaluate((value) => {
      document.documentElement.dataset.theme = value;
      localStorage.setItem("starlight-theme", value);
    }, theme);
    await expect(page.locator("html")).toHaveAttribute("data-theme", theme);
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
    );
    expect(overflow).toBeLessThanOrEqual(1);
  }
});

test("the homepage switches examples and separates the logo layers", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("./");
  const diagram = page.getByRole("button", { name: "Keep layers separated" });
  const labels = diagram.locator(".labels");
  const top = diagram.locator(".top");
  await page.mouse.move(0, 0);
  await expect(labels).toHaveCSS("opacity", "0");
  const rest = await top.evaluate((layer) => layer.getBoundingClientRect().top);
  await diagram.hover();
  await expect(labels).toHaveCSS("opacity", "1");
  expect(await top.evaluate((layer) => layer.getBoundingClientRect().top)).toBeLessThan(rest);
  await page.mouse.move(0, 0);
  await expect(labels).toHaveCSS("opacity", "0");
  await diagram.click();
  await page.mouse.move(0, 0);
  await expect(labels).toHaveCSS("opacity", "1");
  await expect(diagram).toHaveAttribute("aria-pressed", "true");
  await page.getByRole("heading", { level: 1 }).click();
  await page.keyboard.press("Escape");
  await expect(labels).toHaveCSS("opacity", "1");
  await diagram.click();
  await expect(labels).toHaveCSS("opacity", "0");
  await diagram.focus();
  await page.keyboard.press("Enter");
  await expect(labels).toHaveCSS("opacity", "1");
  await page.keyboard.press("Space");
  await expect(labels).toHaveCSS("opacity", "0");
  const examples = page.getByRole("group", { name: "Choose a Python example" });
  const examplePosition = () => examples.evaluate((e) => e.getBoundingClientRect().top + scrollY);
  const position = await examplePosition();
  await examples.getByRole("button", { name: "User" }).click();
  expect(await examplePosition()).toBeCloseTo(position, 0);
  await expect(page.locator("main pre:visible")).toContainText("iter_history");
  await examples.getByRole("button", { name: "Raw API" }).click();
  expect(await examplePosition()).toBeCloseTo(position, 0);
  await expect(page.locator("main pre:visible")).toContainText("HelpGetConfig");
  await expect(page.getByRole("link", { name: /make your first raw call/i })).toHaveAttribute(
    "href",
    sitePath("start/raw-api/"),
  );
});

test("tapping the artwork opens and folds it without hover", async ({ browser, baseURL }) => {
  const page = await browser.newPage({
    baseURL,
    hasTouch: true,
    isMobile: true,
    viewport: { width: 390, height: 844 },
  });
  try {
    await page.goto("./");
    const diagram = page.getByRole("button", { name: "Keep layers separated" });
    await diagram.tap();
    await expect(diagram.locator(".labels")).toHaveCSS("opacity", "1");
    await diagram.tap();
    await expect(diagram.locator(".labels")).toHaveCSS("opacity", "0");
  } finally {
    await page.close();
  }
});

test("folds follow navigation even when an earlier visit closed the group", async ({ page }) => {
  await page.goto("./guides/updates/");
  const active = page.locator('nav[aria-label="Main"] a[aria-current="page"]');
  await expect(active).toBeVisible();
  await page
    .getByRole("navigation", { name: "Main" })
    .locator('summary[aria-label="Browse Guides"]')
    .click();
  await expect(active).toBeHidden();
  await page.goto("./start/quickstart/");
  await page
    .getByRole("navigation", { name: "Quick links" })
    .getByRole("link", { name: "Guides" })
    .click();
  await expect(active).toBeVisible();
  await page.goto("./project/codebase/architecture/");
  await expect(active).toBeVisible();
  await page.goto("./reference/telegram/functions/messages/send-message/");
  const selected = page.locator('nav[aria-label="Main"] a[aria-current="page"]');
  await expect(selected).toHaveAttribute(
    "href",
    sitePath("reference/telegram/functions/messages/send-message/"),
  );
  await expect(selected).toBeVisible();
});

test("tables end before the next paragraph and the first heading has only one separator", async ({
  page,
}) => {
  await page.goto("./guides/updates/");
  const table = page.locator("table").first();
  await expect(table.locator("tbody tr")).toHaveCount(4);
  await expect(table.locator("xpath=following-sibling::*[1]")).toHaveJSProperty("tagName", "P");
  await page.goto("./concepts/floodwait/");
  const headings = page.locator("main .sl-heading-wrapper.level-h2");
  await expect(headings.first()).toHaveCSS("border-top-width", "0px");
  await expect(headings.nth(1)).toHaveCSS("border-top-width", "1px");
  await page.setViewportSize({ width: 1400, height: 2000 });
  await page.goto("./reference/telegram/types/base/file-hash/");
  const footer = page.getByRole("navigation", { name: "Project links" });
  await expect(footer).toBeVisible();
  const rect = await footer.boundingBox();
  expect(rect!.y + rect!.height).toBeGreaterThan(1930);
});

test("filtering the blog is shareable, reversible and agrees with RSS", async ({
  page,
  request,
}) => {
  await page.goto("./blog/");
  await expect(page.getByRole("navigation", { name: "Main", exact: true })).toHaveCount(0);
  const articles = page.getByRole("article");
  const total = await articles.count();
  const addresses = await articles
    .locator("a")
    .evaluateAll((anchors) => anchors.map((a) => a.getAttribute("href")));
  await page.getByRole("button", { name: "Performance", exact: true }).click();
  await expect(page).toHaveURL(/[?]tag=Performance$/u);
  const selected = await articles.count();
  expect(selected).toBeGreaterThan(0);
  expect(selected).toBeLessThan(total);
  await page.reload();
  await expect(articles).toHaveCount(selected);
  await page.goBack();
  await expect(articles).toHaveCount(total);
  const feedLink = await page.locator('link[type="application/rss+xml"]').getAttribute("href");
  const feed = await request.get(feedLink!);
  expect(feed.ok()).toBe(true);
  const urls = await page.evaluate(
    (xml) =>
      Array.from(
        new DOMParser().parseFromString(xml, "application/xml").querySelectorAll("item link"),
        (node) => node.textContent,
      ),
    await feed.text(),
  );
  expect(urls).toEqual(addresses.map((item) => new URL(item!, PUBLIC_SITE).href));
  await page.evaluate(() => document.fonts.ready);
  const rows = await articles.evaluateAll((cards) =>
    cards.map((card) => ({
      top: Math.round(card.getBoundingClientRect().top),
      tags: Math.round(card.querySelector(".topics")!.getBoundingClientRect().bottom),
    })),
  );
  for (const row of rows) {
    expect(rows.find((other) => other.top === row.top)?.tags).toBe(row.tags);
  }
  await articles.first().getByRole("link").click();
  const adjacent = page.getByRole("navigation", { name: "More articles" });
  await expect(adjacent.locator('[rel="prev"]')).toHaveCount(0);
  await expect(adjacent.locator('[rel="next"]')).toHaveAttribute("href", addresses[1]!);
  await adjacent.locator('[rel="next"]').click();
  await expect(adjacent.locator('[rel="prev"]')).toHaveAttribute("href", addresses[0]!);
  await page.goto(addresses.at(-1)!);
  await expect(adjacent.locator('[rel="next"]')).toHaveCount(0);
  await expect(adjacent.locator('[rel="prev"]')).toHaveAttribute("href", addresses.at(-2)!);
  await expect(page.locator("time")).toBeVisible();
  await expect(page.locator('meta[property="article:tag"]').first()).toHaveAttribute(
    "content",
    /\S/u,
  );
});

test("social previews, Markdown negotiation and the discovery files agree", async ({
  page,
  request,
}) => {
  const cards = new Set<string>();
  const documents = new Map<string, string>();
  for (const route of [
    "",
    "tutorial/source/",
    "reference/python/miniproto/client/client/send-message/",
    "blog/raw-shards/",
    "benchmarks/",
  ]) {
    await page.goto(sitePath(route));
    const md = sitePath(route ? route.slice(0, -1) + ".md" : "index.md");
    await expect(page.locator('link[rel="alternate"][type="text/markdown"]')).toHaveAttribute(
      "href",
      md,
    );
    const response = await request.get(md);
    expect(response.headers()["content-type"]).toMatch(/^text\/markdown/iu);
    const content = await response.text();
    documents.set(md, content);
    expect(content.startsWith("# ")).toBe(true);
    expect(content).toContain(siteUrl(route));
    if (route === "tutorial/source/") {
      expect(content).toContain(
        readFileSync(join(DOCS_ROOT, "../examples/checklist_bot.py"), "utf8").trimEnd(),
      );
    }
    const redirect = await request.get(sitePath(route) + "?check=1&to=%2Fblog", {
      headers: { Accept: "text/html;q=0.2, text/markdown" },
      maxRedirects: 0,
    });
    expect(redirect.status()).toBe(307);
    expect(redirect.headers().location).toBe(md + "?check=1&to=%2Fblog");
    expect(redirect.headers().vary).toMatch(/Accept/iu);
    expect(redirect.headers()["cache-control"]).toContain("no-store");
    await expect(page.locator('meta[property="og:image"]')).toHaveAttribute(
      "content",
      siteUrl(socialPath(route)),
    );
    await expect(page.locator('meta[name="twitter:image"]')).toHaveAttribute(
      "content",
      siteUrl(socialPath(route)),
    );
    const dimensions = await page.evaluate(
      async (path) => {
        const img = new Image();
        img.src = path;
        await img.decode();
        return [img.naturalWidth, img.naturalHeight];
      },
      sitePath(socialPath(route)),
    );
    expect(dimensions).toEqual([1200, 630]);
    const file = await request.get(sitePath(socialPath(route)));
    cards.add((await file.body()).toString("base64"));
  }
  expect(cards.size).toBe(SHARED_CARDS ? 1 : documents.size);
  if (SHARED_CARDS) {
    expect((await request.head(sitePath("blog/og.jpg"))).status()).toBe(404);
  }
  for (const accept of [
    "*/*",
    "text/markdown;q=0",
    "text/markdown, text/html",
    "text/markdown;q=.5, text/*;q=.7",
  ]) {
    const res = await request.get(sitePath("tutorial/"), {
      headers: { Accept: accept },
      maxRedirects: 0,
    });
    expect(res.status()).toBe(200);
    expect(res.headers()["content-type"]).toContain("text/html");
    expect(res.headers().vary).toMatch(/Accept/iu);
  }
  const missing = await request.get(sitePath("unknown-route/"), {
    headers: { Accept: "text/markdown" },
    maxRedirects: 0,
  });
  expect(missing.status()).toBe(404);
  const robots = await request.get(sitePath("robots.txt"));
  expect(await robots.text()).toContain(siteUrl("sitemap.xml"));
  const map = await request.get(sitePath("sitemap.xml"));
  expect(await map.text()).toContain(siteUrl("tutorial/source/"));
  const index = await request.get(sitePath("llms.txt"));
  expect(index.headers()["content-type"]).toMatch(/^text\/plain/iu);
  const listing = await index.text();
  const lessonUrls = Array.from(
    listing.matchAll(/\]\((https?:\/\/[^)]+\/tutorial\/[^)]+\.md)\)/gu),
    (m) => m[1],
  );
  await page.goto(sitePath("tutorial/"));
  const lessons = await page
    .locator('details[data-section="' + sitePath("tutorial/") + '"] > ul a')
    .evaluateAll((nodes) => nodes.map((a) => a.getAttribute("href")!.replace(/\/$/u, ".md")));
  expect(lessons.length).toBeGreaterThan(1);
  expect(lessonUrls).toEqual(lessons.map((url) => new URL(url, PUBLIC_SITE).href));
  const full = await request.get(sitePath("llms-full.txt"));
  expect(full.status()).toBe(200);
  expect(full.headers()["content-type"]).toMatch(/^text\/plain/iu);
  const bundle = await full.body();
  for (const [path, content] of documents) {
    expect(bundle.includes(content), `Missing ${path} in llms-full.txt`).toBe(true);
  }
});

test("the load comparison separates encrypted events, replay readers and handler costs", async ({
  page,
  request,
}) => {
  await page.goto("./benchmarks/");
  const chart = page.locator("[data-load]");
  const selectors = chart.locator("[data-client]");
  await expect(selectors.first().locator("option")).toHaveCount(4);
  await selectors.last().selectOption("pyroblack");
  await expect(chart.getByRole("slider")).toHaveAttribute("aria-valuetext", /PyroBlack \(tuned\)/);
  await chart.getByLabel("Workload").selectOption("replay");
  await expect(selectors.first().locator("option")).toHaveCount(11);
  await selectors.first().selectOption("gotd");
  await chart.getByLabel("Handler").selectOption("both");
  await expect(selectors.last()).toBeHidden();
  await expect(chart.getByRole("slider")).toHaveAttribute(
    "aria-valuetext",
    /gotd · fast.*gotd · pause/,
  );
  await chart.getByRole("button", { name: "Delivery" }).click();
  await expect(chart.getByRole("slider")).toHaveAttribute("aria-valuetext", /ms/);
  await chart.getByLabel("Workload").selectOption("delivery");
  await chart.getByLabel("Handler").selectOption("0");
  await expect(selectors.last()).toBeVisible();
  expect(await selectors.first().inputValue()).not.toBe(await selectors.last().inputValue());
  const bars = page.locator("#bursts");
  await expect(bars.locator("figure:visible li")).toHaveCount(4);
  await bars.getByRole("button", { name: "Replay" }).click();
  await expect(bars.locator("figure:visible li")).toHaveCount(11);
  await bars.getByRole("button", { name: "Busy CPU" }).click();
  await expect(bars.locator("figure:visible li.ours .value")).toContainText("%");
  await page.locator("#live summary").first().click();
  await expect(page.locator("#live tbody tr")).toHaveCount(11);
  const link = page.getByRole("link", { name: /download the benchmark code/i });
  const archive = await request.get((await link.getAttribute("href"))!);
  expect(archive.ok()).toBe(true);
  const files = unzipSync(await archive.body());
  const prefix = "miniproto-benchmarks/";
  const paths = Object.keys(files)
    .filter((name) => !name.endsWith("/"))
    .toSorted();
  expect(paths).toEqual(["LICENSE", ...benchmarkFiles].map((name) => prefix + name).toSorted());
  for (const name of ["LICENSE", ...benchmarkFiles]) {
    const folder = name === "LICENSE" ? ".." : "../examples/benchmarks";
    expect(Buffer.from(files[prefix + name]), name).toEqual(
      readFileSync(join(DOCS_ROOT, folder, name)),
    );
  }
});

test("the recipes page serves the same programs as the checkout and its Markdown export", async ({
  page,
  request,
}) => {
  await page.goto("./recipes/examples/");
  const markdown = await (await request.get(sitePath("recipes/examples.md"))).text();
  const links = page.locator("main a[download]");
  const filenames = readdirSync(join(DOCS_ROOT, "../examples")).filter((name) =>
    name.endsWith(".py"),
  );
  expect(
    (
      await links.evaluateAll((nodes) => nodes.map((node) => node.getAttribute("download")!))
    ).toSorted(),
  ).toEqual(filenames.toSorted());
  for (const name of filenames) {
    const href = await links.and(page.locator('[download="' + name + '"]')).getAttribute("href");
    expect(href).toBe(sitePath("examples/" + name));
    expect(markdown).toContain(new URL(href!, PUBLIC_SITE).href);
    const file = await request.get(href!);
    expect(file.ok()).toBe(true);
    expect(await file.text()).toEqual(readFileSync(join(DOCS_ROOT, "../examples", name), "utf8"));
  }
});

test("the benchmark charts work with keyboard, pointer and a narrow layout", async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 815 });
  await page.goto("./benchmarks/");
  const load = page.locator("[data-load]");
  const before = await load.locator('path[data-run="0"]').getAttribute("d");
  await load.getByRole("button", { name: "Memory" }).click();
  await expect(load.locator('path[data-run="0"]')).not.toHaveAttribute("d", before!);
  const slider = load.getByRole("slider");
  const anchor = Number(await slider.inputValue());
  await slider.focus();
  await page.keyboard.press("ArrowRight");
  await expect(slider).toHaveValue(String(anchor + 1));
  await expect(slider).toHaveAttribute("aria-valuetext", /MiB/);
  const transfer = page.locator("#transfers");
  const fast = await transfer.locator("figure:visible li.ours .value").innerText();
  await transfer.getByRole("button", { name: "+50 ms", exact: true }).click();
  const remote = await transfer.locator("figure:visible li.ours .value").innerText();
  expect(remote).not.toEqual(fast);
  await transfer.getByRole("button", { name: "Upload", exact: true }).click();
  await transfer.getByRole("button", { name: "CPU cost" }).click();
  await expect(transfer.locator("figure:visible li.ours .value")).toContainText("s/GiB");
  const requests = page.locator("#requests");
  await requests.getByRole("button", { name: "CPU per call" }).click();
  const cpu = requests.locator("figure:visible li.ours .value");
  const singleCost = await cpu.innerText();
  await requests.getByRole("button", { name: "16 callers" }).click();
  await expect(cpu).toContainText("µs");
  expect(await cpu.innerText()).not.toEqual(singleCost);
  await expect(page.locator("#codecs figure:visible li")).toHaveCount(11);
  for (const button of await page.locator(".lab button").all()) {
    await button.click();
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(
      375,
    );
  }
});

function escapeRegex(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function authoredSidebarRoutes(): string[] {
  const sections = [
    "start",
    "tutorial",
    "guides",
    "concepts",
    "recipes",
    "faq",
    "project",
    "codebase",
  ];
  const sources = sections.flatMap((section) => markdownSources(join(DOCS_ROOT, section)));
  return sources.map((source) => {
    const header = /^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/u.exec(
      readFileSync(source, "utf8"),
    )?.[1];
    const slug = header ? /^slug:\s*["']?(\/[^"'\r\n]*)["']?\s*$/mu.exec(header)?.[1] : undefined;
    if (!slug) {
      throw new Error(`Authored sidebar page requires a public frontmatter slug: ${source}`);
    }
    return `/${slug.trim().split("/").filter(Boolean).join("/")}/`;
  });
}

function markdownSources(directory: string): string[] {
  return readdirSync(directory, { withFileTypes: true }).flatMap((entry) => {
    const source = join(directory, entry.name);
    return entry.isDirectory()
      ? markdownSources(source)
      : entry.isFile() && entry.name.endsWith(".md")
        ? [source]
        : [];
  });
}

---
title: Deploy the documentation site
description: Build the main documentation site for NGINX or the smaller backup for GitHub Pages.
slug: /project/deployment/
generated: false
---

## Build the site
From the repository root, install the documentation tools and build the main site.
```sh
rustup toolchain install nightly
cargo install cargo-docs-md --locked
uv sync --group docs
pnpm --dir docs-site install --frozen-lockfile
uv run poe docs --check --build --skip-install
```
The command checks the committed references, builds the site and Pagefind search index, then runs the browser and link checks. Deploy `docs-site/dist/` as one directory. The search results point to files from that build. Mixing two builds can leave readers with missing pages.  
The main site uses `https://miniproto.edm115.dev` and the root path `/`. To host a copy elsewhere, set `MINIPROTO_DOCS_SITE` to the origin and `MINIPROTO_DOCS_BASE` to the path prefix. These settings affect social cards, feed links and the URLs in the Markdown exports.

## Read the site as Markdown
Open `/index.md` for the homepage. For another page, replace the trailing slash with `.md`, as in `/guides/updates.md`. On the main site and in the local preview, you can also ask for Markdown at the regular page URL.
```sh
curl -L -H 'Accept: text/markdown' https://miniproto.edm115.dev/guides/updates/
```
The server redirects to the corresponding Markdown file when the client prefers Markdown. HTML wins a tie. The redirect keeps query parameters and sends `Vary: Accept` so a cache can distinguish the two responses. A request's `Content-Type` describes what you send in the request body. Use `Accept` to select the reply.  
The [short index](https://miniproto.edm115.dev/llms.txt) links to the guides, blog and reference entry points. The [full text](https://miniproto.edm115.dev/llms-full.txt) includes thousands of generated reference pages. Download an individual file when you only need one method. [RSS](https://miniproto.edm115.dev/blog/rss.xml) lists articles in the same order as the [blog](../blog/index.md).

## Run the Alpine documentation image
Package an existing root build with Docker. The example maps the internal port to a different host port so you can test directory redirects.
```sh
docker build --file docs-site/Dockerfile --tag miniproto-docs .
docker run --rm --publish 127.0.0.1:8080:6743 miniproto-docs
```
The default target checks the static files before copying them into `nginxinc/nginx-unprivileged:stable-alpine`. NGINX runs as UID 101 on port 6743. It uses its bundled JavaScript module for content negotiation. The container serves the exported files and checks its own homepage. It needs no database or application server.  
From a second terminal at the repository root, run the browser checks against the container.
```sh
MINIPROTO_DOCS_TEST_PORT=8080 MINIPROTO_DOCS_BASE=/ pnpm --dir docs-site test:site
```
To build and package the entire site in Docker, use the source target.
```sh
docker build --file docs-site/Dockerfile --target source-runtime --build-arg MINIPROTO_DOCS_SITE=https://miniproto.edm115.dev --tag miniproto-docs .
```
This target uses Node 26 and the pnpm version pinned in `docs-site/package.json`. BuildKit caches the package store. Pass `--build-arg NODE_OPTIONS=--max-old-space-size=4096` if Node needs a larger heap.

## Build the GitHub Pages backup
The [documentation workflow](https://github.com/EDM115/miniproto/blob/master/.github/workflows/docs.yml) uses the project prefix and a shared social card. To reproduce it locally, run the following from the checkout.
```sh
MINIPROTO_DOCS_SITE=https://edm115.github.io MINIPROTO_DOCS_BASE=/miniproto MINIPROTO_DOCS_CARDS=shared uv run poe docs --check --build --skip-install
```
The backup publishes explicit Markdown URLs such as `/miniproto/guides/updates.md`. GitHub Pages controls response headers, so use those paths directly. The build also emits `sitemap.xml` and `robots.txt` under the prefix. Crawlers look for their rules at the host root, which a project site cannot control.  
Only runs from `master` publish to `gh-pages`. Set GitHub Pages to serve that branch from its root.

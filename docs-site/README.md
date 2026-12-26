# miniproto documentation site

This static Astro/Starlight site loads canonical Markdown from `../docs`. It leaves handwritten files in place and excludes `docs/THOUGHTS.md` from content loading and search.  
The [bot tutorial](../docs/tutorial/index.md) links to the executable [checklist program](../examples/checklist_bot.py). The site builds its download endpoint and source listing from that single file. Keep the source in the Docker builder context. Local exercises run from their Python code fences in `tests/tooling/test_checklist_bot.py`. The browser suite walks the full lesson sequence and downloads the file under the configured base.

## Frontend-only iteration

Use the current Node.js 26 with pnpm 12. From this directory, invoke pnpm directly:

```zsh
pnpm install --frozen-lockfile
pnpm dev
pnpm format
pnpm lint
pnpm check
pnpm build
pnpm test:site
pnpm brand:check
```

`MINIPROTO_DOCS_SITE` sets the canonical site origin and `MINIPROTO_DOCS_BASE` sets its deploy path. The default base is `/`, which is suitable for local previews, a VPS container and any origin-root static host. The GitHub workflow explicitly sets `MINIPROTO_DOCS_BASE=/miniproto` because a project Pages site is served below the repository name.

## Blog and public files

Articles live under `docs/blog/` with a `/blog/` slug, a quoted ISO date, tags and an order within that date. Use the splash template so the article has its own reading column. Add a link to the source index and use `ArticleArt.astro` for its illustration. Both the HTML listing and `/blog/rss.xml` use the same ordering.  
The publication integration builds `/index.md`, page-specific `.md` files, `/llms.txt`, `/llms-full.txt`, `/robots.txt` and `/sitemap.xml`. It also creates 1200 × 630 JPEG cards beside the HTML pages. The static preview and the container use the same Accept negotiation code. Try `curl -L -H 'Accept: text/markdown' http://127.0.0.1:4321/start/` while the preview is running.  
Development and local preview use the requested host and port for metadata and discovery links. Set `MINIPROTO_DOCS_SITE` when you need the static preview to reproduce a deployment's canonical links. The sidebar loads `/reference/navigation.json` only when an API branch opens. Its links come from the reference manifest, so regenerate the reference after changing the Python, Rust or Telegram API.

## Reproducing the benchmark charts

The [benchmark source](../examples/benchmarks/README.md) lives under `examples/benchmarks/`. Start at the repository root to reproduce the Python event comparison.

```sh
uv sync --group docs
uv run maturin develop --release --locked
uv run poe bench-clients setup --python-only
uv run poe bench-clients smoke --python-only
uv run poe bench-clients events
```

The task copies the listed sources to `.tmp/benchmark-work/` and keeps competing libraries, build products and raw samples there. The site creates the public ZIP from the same `files.json` list and the repository license. The site build never installs a competing Telegram library. The full offline run produces chart data in `.tmp/benchmark-work/charts/`. The live task requires an explicit flag and application credentials, and runs without a user or bot login. Keep credentials, raw results, dependency directories and build products out of the archive.

## Redeploy on the VPS

Run this from the repository root on the VPS with `cargo-update` installed. Use a shell that stops on errors so a failed build leaves the current container running.

```sh
git pull
rustup update && cargo install-update -a
cargo check
uv sync --group docs --frozen
cargo build --release --all-features
uv run maturin build --release
pnpm --dir docs-site i --frozen-lockfile
MINIPROTO_DOCS_SITE=https://miniproto.edm115.dev MINIPROTO_DOCS_BASE=/ pnpm --dir docs-site build
docker build --file docs-site/Dockerfile --tag miniproto-docs .
docker rm -f miniproto-docs
docker run --detach --name miniproto-docs --publish 6743:6743 miniproto-docs
```

[Docker publishes port 6743 on all host interfaces by default](https://docs.docker.com/engine/network/port-publishing/). To limit access to the host's NGINX proxy, use `--publish 127.0.0.1:6743:6743` on the last line.

## Alpine container

The [VPS reverse proxy](https://github.com/EDM115/website#nginx-setup-on-my-vps) connects to the host at `127.0.0.1:6743`. Check the published address with `docker port miniproto-docs 6743/tcp`. The container's health check only tests its internal listener. See the [deployment guide](../docs/project/deployment.md#run-the-alpine-documentation-image) for troubleshooting.

For [local redirect tests](../docs/project/deployment.md#test-directory-redirects-locally), publish a separate container on host port 8080 to catch redirects that expose the internal port. Leave `MINIPROTO_DOCS_TEST_PORT` unset for the usual static preview.

To build the site and package it in one Docker invocation, use the `source-runtime` target. It uses `node:26-alpine` and the pnpm version declared by `package.json` (`pnpm@12.31.0`). The source build uses Node’s default heap limit. To override it, pass `--build-arg NODE_OPTIONS=--max-old-space-size=4096` to Docker. Build the static artifact first and use the default target when that headroom is unavailable.

```zsh
docker build --file docs-site/Dockerfile --target source-runtime --build-arg MINIPROTO_DOCS_SITE=https://miniproto.edm115.dev --tag miniproto-docs .
```

## Complete repository pipeline

From the repository root, install the Python documentation group and run the single orchestrator:

```zsh
rustup toolchain install nightly
cargo install cargo-docs-md --locked
uv sync --group docs
uv run poe docs
uv run poe docs --check
uv run poe docs --check --build
```

The default command generates and reconciles only `docs/reference/`. `--check` generates into an isolated task-owned tree and fails on committed drift without modifying the reference. `--build` additionally performs the frozen pnpm install, Astro content/type check, static Pagefind build, browser acceptance and route/link/search/artifact validation. Generated Python, Telegram and Rust Markdown stays committed, only dependency caches, intermediate extractors and static build output are ignored.

## GitHub Pages publication

The Pages backup uses `MINIPROTO_DOCS_SITE=https://edm115.github.io`, `MINIPROTO_DOCS_BASE=/miniproto` and `MINIPROTO_DOCS_CARDS=shared`. The last setting skips the social renderer and uses `social-card.png` on every page. Keep those variables set when running browser checks for that artifact. GitHub Pages serves the explicit `.md` paths. Header negotiation requires the local preview or NGINX.  
The documentation workflow builds on pushes to `master` and on manual dispatch. Only runs from `master` publish the validated `docs-site/dist/` artifact at the root of `gh-pages`, preserving that branch's deployment history. The static output stays ignored on `master`.

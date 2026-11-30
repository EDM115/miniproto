# miniproto documentation site

This static Astro/Starlight site loads canonical Markdown from `../docs`. It leaves handwritten files in place and excludes `docs/THOUGHTS.md` from content loading and search.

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

## Alpine container

Build and validate the root-hosted static artifact, then package it in the unprivileged NGINX runtime from the repository root:

```zsh
MINIPROTO_DOCS_SITE=https://miniproto.edm115.dev MINIPROTO_DOCS_BASE=/ pnpm --dir docs-site build
docker build --file docs-site/Dockerfile --tag miniproto-docs .
docker run --rm --publish 6743:6743 miniproto-docs
```

To build the site and package it in one Docker invocation, use the `source-runtime` target. It uses `node:26-alpine` and the pnpm version declared by `package.json` (`pnpm@12.23.0`). The source build uses Node’s default heap limit. To override it, pass `--build-arg NODE_OPTIONS=--max-old-space-size=4096` to Docker. Build the static artifact first and use the default target when that headroom is unavailable.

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

The documentation workflow builds on pushes to `master` and on manual dispatch. Only runs from `master` publish the validated `docs-site/dist/` artifact at the root of `gh-pages`, preserving that branch's deployment history. The static output stays ignored on `master`.

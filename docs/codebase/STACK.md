---
title: Technology Stack
description: Runtime, dependency, build, documentation and environment map for contributors working on miniproto.
slug: /project/codebase/stack/
generated: false
---

## Runtime summary

| Area                       | Value                                                                                                                                                                | Evidence                                                                 |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Public implementation      | Python package with a `src/` layout                                                                                                                                  | `pyproject.toml`, `src/miniproto/__init__.py`                            |
| Python runtime             | CPython 3.13+ with CI coverage for standard 3.13, 3.14 and 3.15 and GIL-disabled 3.14t and 3.15t                                                                     | `pyproject.toml`, `.github/workflows/ci.yml`                             |
| Native runtime             | Rust 2024 edition, minimum Rust 1.101, compiled as the `miniproto_native` `cdylib`                                                                                   | `rust/miniproto/Cargo.toml`                                              |
| Python build system        | Maturin/PyO3 mixed Python-Rust package                                                                                                                               | `pyproject.toml`, `rust/miniproto/Cargo.toml`                            |
| Package managers           | `uv` for Python, Cargo for Rust, the current pnpm 12 release for the site                                                                                            | `uv.lock`, `Cargo.lock`, `docs-site/package.json`                        |
| Documentation frontend     | Astro 7.5.3 and Starlight 0.43.4, statically prerendered with Pagefind 1.6.0                                                                                         | `docs-site/package.json`, `docs-site/astro.config.ts`                    |
| Documentation Node runtime | The current Node.js 26 release with strict Astro TypeScript configuration                                                                                            | `docs-site/.node-version`, `docs-site/tsconfig.json`                     |
| Documentation container    | `node:26-alpine` source build, `alpine:3` artifact check and `nginxinc/nginx-unprivileged:stable-alpine` runtime. Source builds use manifest-selected pnpm `12.31.0` | `docs-site/Dockerfile`, `docs-site/package.json`, `docs-site/nginx.conf` |

The Python API is the supported product surface. The Rust crate is packaged primarily as the private `miniproto._native` acceleration module; its Rust API is not separately stability-promised. Nightly Rust is used only to generate rustdoc JSON and does not replace stable Rust for builds, tests, wheels or releases.

## Production frameworks and dependencies

| Dependency                                   | Version policy                                              | Role                                                                            | Evidence                                                   |
| -------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| `cryptography`                               | 51.0.1 in the current lock, excluded on Intel macOS         | AES/Scrypt fallback where installed and CFFI dependency                         | `pyproject.toml`, `uv.lock`                                |
| `uvloop`                                     | 0.24.0 in the current lock on Linux/macOS                   | Optional optimized asyncio loop selected lazily                                 | `pyproject.toml`, `uv.lock`, `src/miniproto/event_loop.py` |
| `winloop`                                    | 0.8.4 in the current lock on Windows                        | Optional optimized asyncio loop selected lazily                                 | `pyproject.toml`, `uv.lock`, `src/miniproto/event_loop.py` |
| `h11` and `wsproto`                          | 0.16.0 and 1.3.2 in the current lock                        | HTTP and WebSocket protocol parsers, optional `web` extra and development group | `pyproject.toml`, `uv.lock`, `src/miniproto/connection/`   |
| PyO3                                         | `~0.30.1`                                                   | Python extension bindings and free-threaded compatibility                       | `rust/miniproto/Cargo.toml`                                |
| RustCrypto AES/GCM/cipher/hash/Scrypt crates | Exact or compatible versions in Cargo metadata and lockfile | Native MTProto, hashing and protected-session operations                        | `rust/miniproto/Cargo.toml`, `Cargo.lock`                  |
| `crc32fast`                                  | `~1.5.6`                                                    | CRC32 for full TCP framing                                                      | `rust/miniproto/Cargo.toml`, `Cargo.lock`                  |
| SQLite                                       | Python standard-library `sqlite3`                           | Per-domain encrypted durable session storage                                    | `src/miniproto/session/storage.py`                         |

There is no application web framework, ORM, remote database client, telemetry exporter or message-queue dependency in the runtime package. Telegram MTProto is the external service protocol; asyncio streams own network I/O.

## Development toolchain

| Tool                                      | Purpose                                                                                                                                        | Evidence                                                                            |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Ruff 0.17.8                               | Python formatting, imports, linting, security/style rules                                                                                      | `pyproject.toml`, `uv.lock`                                                         |
| ty 1.5.0                                  | Python static type checking against Python 3.13 semantics                                                                                      | `pyproject.toml`, `uv.lock`                                                         |
| pytest 9.2.0                              | Unit, fake-server, integration, stress, workflow and documentation tests                                                                       | `pyproject.toml`, `tests/`                                                          |
| Maturin 1.17.1                            | Editable native builds, wheels and source distributions                                                                                        | `pyproject.toml`, `.github/workflows/build-wheels.yml`                              |
| Griffe 2.5.0 + griffe2md 1.5.2            | Static Python API extraction and Markdown rendering without importing the package                                                              | `pyproject.toml`, `tools/docs/generate_python.py`                                   |
| Nightly Rust + cargo-docs-md              | Rustdoc JSON extraction and Markdown fragments for committed Rust reference pages                                                              | `tools/docs/generate_rust.py`                                                       |
| Astro/Starlight/Pagefind/Playwright/Sharp | Static docs, search, browser acceptance and deterministic brand derivatives                                                                    | `docs-site/package.json`, `docs-site/playwright.config.ts`                          |
| Oxfmt 0.84.0 + Oxlint 1.99.0              | Formatting for supported docs-site files and type-aware linting for maintained TypeScript                                                      | `docs-site/package.json`, `docs-site/oxfmt.config.ts`, `docs-site/oxlint.config.ts` |
| Jiti 2.7.0 + `@types/node` 26.6.12        | Direct execution and Node.js typing for the docs-site TypeScript helper CLIs                                                                   | `docs-site/package.json`, `docs-site/scripts/`                                      |
| GitHub Actions                            | Python/Rust quality, benchmarks, schema freshness, docs, live opt-ins, attested dispatch-only release artifacts and protected OIDC publication | `.github/workflows/`                                                                |

## Key commands

```pwsh
uv sync --group docs --frozen
uv run ruff format --check .
uv run ruff check .
uv run ty check
uv run pytest
pnpm --dir docs-site format
pnpm --dir docs-site lint
pnpm --dir docs-site check
cargo fmt --check
cargo clippy --workspace --all-targets --all-features -- -D warnings
cargo test --workspace --all-features
uv run poe docs --check --build --skip-install
uv run poe release-artifacts --help
uv run poe release-check --offline --artifacts-dir .tmp/release-offline
```

Contributor tasks are declared under `[tool.poe.tasks]` in `pyproject.toml`. Use the focused commands in the [development guide](../project/development.md) when an aggregate stage fails.

## Environment and configuration

- Public client configuration is immutable `ClientConfig`/`TransportConfig` data. Credentials, session storage, timeouts, queue bounds, retry limits, datacenter selection and media budgets enter through those objects; see `src/miniproto/config.py`.
- Durable default storage obtains its key from constructor material or `MINIPROTO_SESSION_KEY`. Live/integration/benchmark environment names are documented in `.env.example`; the real `.env` is ignored and must not be inspected, committed or copied into artifacts.
- Normal operation is a Python process with network access to Telegram and filesystem access only when durable sessions or path downloads are selected. The documentation artifact is static and has no runtime Node/Python/Rust/search service dependency.
- The checked-in documentation container serves the prepared root-base artifact as unprivileged UID 101 on port 6743. Its default target packages `docs-site/dist/`; the optional `source-runtime` target builds the same artifact with Node.js and pnpm inside Alpine before copying only the static files into NGINX. It is a documentation deployment image, not a container contract for the Python SDK or its wheel matrix.
- No Kubernetes, Compose or other orchestration configuration is checked in. Wheel automation uses GitHub-hosted runners and official manylinux/musllinux build environments independently of the documentation image.

## Evidence

- `pyproject.toml`
- `uv.lock`
- `Cargo.toml`
- `rust/miniproto/Cargo.toml`
- `docs-site/package.json`
- `docs-site/Dockerfile`
- `docs-site/nginx.conf`
- `.github/workflows/ci.yml`
- `.github/workflows/build-wheels.yml`
- `.github/workflows/publish-release.yml`
- `.env.example`

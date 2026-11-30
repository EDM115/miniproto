# 05 — Documentation, `docs-site` Bugs & AI-Slop Prose

Back to [Audit Index](./README.md).

---

## Live `docs-site` & Generated Reference Bugs

### [DOCS-01] Broken 404 recovery link, `pagefind: false` bypass, missing `layer` facet, stale social card, and broken generated HTML

- **Evidence (including direct inspection of built HTML in `docs-site/dist/`):**
  1. **Broken nested 404 link:** `docs/404.md:8, 13` sets `link: ./` (and `draft: true`); `docs-site/src/components/Hero.astro:25-28` only rewrites `action.link === '/miniproto/'`, so `docs-site/dist/404.html:25` emits `href="./"` — looping back to `/bad/path/` instead of site root on any nested 404.
  2. **`pagefind: false` bypassed & nested `data-pagefind-body`:** `docs-site/src/components/MarkdownContent.astro:5` unconditionally wraps `<DefaultMarkdownContent>` in `<div data-pagefind-body>`, overriding `pagefind: false` on `docs/404.md:6` and producing nested `<main data-pagefind-body><div ...><div data-pagefind-body>` on normal pages (verified live in `docs-site/dist/reference/python/miniproto/client/client/send-message/index.html`).
  3. **Broken links & garbled Markdown in rendered Python reference HTML:** Verified live in `docs-site/dist/reference/python/miniproto/client/client/send-message/index.html` (from `griffe2md` in `docs/reference/python/miniproto/client/client/send-message.md:24-44`):
     - **15 dead same-page fragment links** (`<a href="#miniproto.types.Peer">`, `<a href="#str">`, `<a href="#int">`, `<a href="#TypeError">`, `<a href="#ValueError">`, `<a href="#Exception">`, etc.) with no matching anchors on the page.
     - **Garbled kwargs bolding:** `<li>**<strong>kwargs</strong>` from `****kwargs**`.
     - Raw reStructuredText double-backticks `` ``entities`` `` / `` ``kwargs`` `` in source Markdown.
  4. **Duplicate `<h1>` headings across 17 authored pages + Rust + all 4,197 Telegram pages:** All 10 `docs/guides/*.md`, all 7 `docs/codebase/*.md`, `docs/reference/rust/miniproto-native/index.md:27, 63`, and generated Telegram pages (`docs/reference/telegram/functions/help/get-config.md:16`) repeat `# Title` below Starlight frontmatter `title:`, emitting two `<h1>` tags per page. Rust docs also emit broken table anchors (`#crypto`, `#generated-tl`, `#native`).
  5. **Stale social card & missing search facet:** `docs-site/scripts/build-brand.ts:152, 155` hardcodes `0.1.0 ALPHA` and `Python API · Layer 230 schema` into `public/social-card.{svg,png}` (actual: `0.1.1`, Layer 234); `docs-site/src/components/Head.astro:14-20` emits 5 Pagefind filters, omitting the `layer` facet promised in `docs/index.md:57` and `CHANGELOG.md:122`.
  6. **Stale OOM heap cap in Dockerfile:** `docs-site/Dockerfile:18` sets `ENV NODE_OPTIONS=--max-old-space-size=1536` (echoed in `docs-site/README.md:33` and `docs/project/deployment.md:54`), below the heap settings recorded in `docs/THOUGHTS.md:124` as required for Layer 234 (`1792+` / `4096`).
- **Effort:** M | **Risk:** LOW | **Confidence:** HIGH

### [DOCS-02] Published internal `0.1.0` PR #4 LLM scratchpad (`docs/project/pre-merge.md`)

- **Evidence:** `docs/project/pre-merge.md:1-105` (23.8 KB) is published at `/project/pre-merge/` and linked in the live public sidebar (`docs-site/src/sidebar.ts:52`, `docs/project/index.md:14`). It contains unchecked `[ ]` checklists instructing agents on `0.1.0` / Layer 230 / PR #4 from baseline `012b8111` (2026-10-14), citing `.tmp/fixes-5.1/`, `.tmp/doc-review/`, `B1-B4/G1`, and `gh pr view 4` even though `0.1.1` / Layer 234 is already shipped.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Delete `docs/project/pre-merge.md` and remove it from `docs/project/index.md` and `docs-site/src/sidebar.ts`.

### [DOCS-03] Factual errors, contradictory counts/versions, and dead links

- **Evidence:**
  - `docs/project/release.md:39` — says *"attach all **28** immutable assets"* right after listing **44** assets on lines 25–28 (40 wheels + 1 sdist + 1 `.crate` + 2 sidecars).
  - `docs/project/deployment.md:37` — falsely claims `https://miniproto.edm115.dev/` is a project subpath Pages URL (`/` is origin-root; `https://edm115.github.io/miniproto/` is the `/miniproto` subpath URL).
  - `plans/2026-08-19-rust-library-consumption-plan.md:107-108` — two broken relative links to nonexistent `2026-06-26-package-boundary-and-ecosystem-intent.md` and `2026-08-12-v0.1.0-alpha-completion-plan.md`, plus stale `0.1.0` / `Wave 5-to-6` / `Wave 6` notes.
  - `docs/codebase/TESTING.md:12` — cites `pytest 9.1.1` (actual `pyproject.toml:38`: `pytest~=9.2.0`).
  - `docs/development.md:107-125` — Tool CLI list omits `miniproto-docs` and `miniproto-docs-rust`.
  - `docs/codebase/CONCERNS.md:17, 58`, `docs/project/release.md:16, 18`, `docs/faked-methods.md:10` — cite deleted `PROGRESS.md`, obsolete 2026-08-19 commit `c815339` ("24 wheel lanes"), and absent `.tmp/wave6-*`/`.tmp/wave7-*` directories.
  - `AGENTS.md:3, 8` — states first release *"will be `0.1.0`"* (`0.1.1` is shipped) with typos (`"Same thig for imagrs"`); `docs/THOUGHTS.md:107` says *"Keep pnpm on major 11"* while `docs-site/package.json:29` uses `pnpm@12.23.0`.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH

---

## Committed Bloat (44.8 MiB of 63.4 MiB Total Tracked Repo)

### [BLOAT-01] 37.55 MiB (4,782 files) of committed generated `docs/reference/` + 7.3 MiB of unused brand assets

- **Evidence:**
  - `docs/reference/` accounts for **4,782 files / 37.55 MiB** (`59.3%` of total tracked repo bytes), including **4,197 Telegram per-symbol Markdown files**. Even `astro check` took `1m 10s` just syncing content (measured live), and full Astro builds required `experimental.collectionStorage: "chunked"` (`astro.config.ts:28`) and custom V8 heap tuning (`THOUGHTS.md:124`) to survive OOMs.
  - Every single one of the 4,197 Telegram Markdown pages (verified live in `docs/reference/telegram/functions/help/get-config.md:45-95`) repeats ~1.5 KB of identical boilerplate: **Provenance**, **Source-diff notes** (full `tdlib_vs_core` and `tdlib_vs_tdesktop` counts + symbol lists), and a useless **Class reference** snippet (`# Refer to the raw request class without constructing it or calling Telegram\nrequest_type = HelpGetConfig`) — ~6+ MB of pure verbatim repetition!
  - `docs-site/src/assets/brand/concepts/` commits **33 files / 7.04 MiB** across 8 concept folders (`01-protocol-aperture` .. `08-schema-prism`), including 16 `ideation.png`/`preview.png` renders; `build-brand.ts:10` uses ONLY `concepts/03-packet-loom/logo.svg` (~2 KiB).
  - `docs-site/src/assets/brand/fonts/` commits **275 KiB** of unused TTF/Quicksand fonts from rejected concepts (`NunitoSans-ExtraBold.ttf`, `Quicksand-Variable.ttf`, `Quicksand-SemiBold-miniproto.woff2`, `OFL-Quicksand.txt`).
- **Effort:** S (brand assets) / M–L (`docs/reference/`) | **Risk:** LOW (brand assets) / MED (CI reference generation) | **Confidence:** HIGH
- **Fix sketch:** Move `concepts/03-packet-loom/logo.svg` to `src/assets/brand/source-mark.svg` and delete `concepts/` + 4 unused fonts. Uncommit `docs/reference/` (generate in `docs.yml`), strip the repeated per-page Provenance/Source-diff/Class-reference boilerplate (link once to a single schema-provenance page), and evaluate rendering Telegram reference via a single Astro dynamic route backed by `tools/schema/schema.json` + `rpc-errors.json`.

---

## Redundant Documentation & AI-Slop Prose

### [DOCS-04] Severe overlap across 61 authored Markdown files (~280 KB)

- **Evidence:**
  - **Bot quickstart duplicated 4x:** `README.md:35-51`, `docs/index.md:30-50`, `docs/start/quickstart.md:10-25`, `docs/start/examples.md:10-27`.
  - **Security & sessions split across 6 pages:** `SECURITY.md`, `docs/session-security.md` (12.9 KB), `docs/guides/string-sessions.md`, `docs/concepts/security-model.md`, `docs/project/security.md` (12-line stub), `docs/recipes/authentication.md` (10-line code-free stub).
  - **Raw API split across 5 pages:** `docs/raw-api.md`, `docs/start/raw-api.md`, `docs/recipes/raw-invocation.md`, `docs/concepts/high-level-and-raw.md`, `docs/concepts/schema-layers.md`.
  - **Near-verbatim concept/guide pairs:** `docs/guides/updates.md` vs `docs/concepts/session-update-state.md`; `docs/guides/native-extension.md` vs `docs/concepts/native-acceleration.md`; `docs/concepts/architecture.md` vs `docs/codebase/ARCHITECTURE.md`; `docs/guides/production-operation.md` vs `docs/project/deployment.md` vs `docs/recipes/deployment.md`; `docs/media.md` (20.2 KB) vs `docs/concepts/transfer-scheduler.md` vs `docs/recipes/transfers.md`.
  - **Catch-all & misplaced files:** `docs/development.md` is a 44 KB grab-bag mixing CLI commands with internal concurrency invariants; 5 root docs (`development.md`, `faked-methods.md`, `media.md`, `raw-api.md`, `session-security.md`) live outside their URL directories and rely on manual frontmatter `slug:` remapping.
- **Effort:** M | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Consolidate to ~18–22 canonical pages (one owner per topic), delete pointer-only stubs (`project/contributing.md`, `project/security.md`, `recipes/authentication.md`, `start/examples.md`), align file paths with URL slugs, and move internal invariants out of `docs/development.md` into `docs/codebase/ARCHITECTURE.md`.

### [DOCS-05] Pervasive AI-slop prose (`stop-slop` audit)

- **Evidence:**
  - **Over-defensive legalistic disclaimers repeated on onboarding pages:**
    - `docs/start/installation.md:31` — *"`uv sync --extra dev,docs` installs development, test and documentation dependencies. It does not authorize a Telegram account or create a session. The import check confirms that Python can import the local package. It does not validate a native wheel or test against live Telegram."*
    - `docs/start/high-level-operation.md:27` — *"A returned `Message` confirms that miniproto decoded Telegram's RPC result, not that other clients displayed it."*
    - `docs/start/quickstart.md:30` — *"It does not prove that message sending, media transfers or live limits will work for every account or data center."*
    - `docs/start/raw-api.md:24` — *"The sample is syntactically complete but deliberately not executed by the offline documentation checks because it contacts Telegram and performs an MTProto key exchange."*
    - `docs/faq/index.md:14` — *"The wheel workflow lists target architectures, but does not prove that a wheel is published or installed in your environment."*
  - **Hedging & filler density across authored `docs/*.md`:** `deterministic` (44x), `deliberately` (22x), `explicitly` (19x), `authoritative` (18x), `remains outside/separate/gated/deferred` (16x), `does not establish/prove/guarantee` (13x), `merely` (4x), plus 14+ formulaic `"X, not Y"` contrasts (`docs/project/contributing.md:10`, `docs/concepts/transfer-scheduler.md:13`, `docs/guides/production-operation.md:45`, `docs/recipes/benchmarks.md:8`).
  - **Leaked internal LLM build/phase jargon:** `docs/session-security.md:57` (`"Phase 2 models..."`), `docs/project/release.md:18` (`.tmp/wave6-20260819-final2/`), `docs/project/pre-merge.md:22, 25` (`B1-B4/G1`), `docs-site/src/assets/brand/concepts/README.md:3` (`"Wave 5 brand brief"`).
  - **Inconsistent shell fences:** identical `uv run` commands randomly rotate between `zsh`, `pwsh`, and `powershell`; `docs/project/migration.md:40` misses a blank line after its heading.
- **Effort:** M (combine with `[DOCS-04]` consolidation) | **Risk:** LOW | **Confidence:** HIGH

---

## Direction / Architectural Options

1. **Data-driven Astro dynamic routes for Telegram raw API (`tools/schema/schema.json` + `rpc-errors.json`):** Replaces 4,197 generated Markdown files (88% of `docs/reference/`), cuts Astro content-sync/build memory and time dramatically, and eliminates V8 OOM fragility across future Telegram layers. *(Effort: M–L; spike first to verify Starlight sidebar and Pagefind metadata integration.)*
2. **Split `client.py` (3,730 L) + migrate SQLite storage to native AES-256-GCM (v3):** Extracts `_CachedSessionStorage`, `_MediaInvokeContext`/`_MediaSenderPool`, and CDN/foreign-DC auth into focused modules while replacing custom HMAC-SHA256-CTR + pure-Python XOR with the crate's existing native AES-256-GCM — fixing custom-crypto audit burden, v1 domain-bypass, header authentication, and the 2.44 s peer-update bottleneck simultaneously. *(Effort: M–L; keep v2 read compatibility.)*
3. **Clean separation between end-user library wheels and repo developer tooling:** Ship only `src/miniproto` + `_native` in wheels, move repo scripts behind `python -m tools.*`, and segregate the 21 `tools/` test files into `tests/tools/`. *(Effort: M.)*

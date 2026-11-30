# 03 — Packaging, Dead Code & CI Hygiene

Back to [Audit Index](./README.md).

---

## Packaging & Dependencies

### [PKG-01] Wheel bundles `tools/` into top-level `site-packages/tools/` and installs 19 internal scripts

- **Evidence:**
  - `pyproject.toml:77-83` — `[tool.maturin] include` bundles `tools/*.py`, `tools/**/*.py`, `tools/**/*.json`, `tools/**/*.tl`, and `tools/**/*.md` into both `sdist` and `wheel`.
  - Live wheel inspection (`miniproto-0.1.1-cp315-cp315-win_amd64.whl`, `16.22 MiB` raw / `2.16 MiB` zip): `tools/` adds **45 files / 4.63 MiB raw / 0.75 MiB zip (~34% of the compressed wheel)** (`tools/schema`: 3.96 MiB raw, `tools/bench`: 0.35 MiB, `tools/docs`: 0.28 MiB, `tools/release_check.py`: 0.04 MiB).
  - Live import check (`python -P -c "import tools, tools.schema"`): resolves directly to `site-packages\tools\__init__.py`, polluting every user's global Python import namespace with a top-level `tools` package.
  - `pyproject.toml:50-69` and `src/miniproto/_cli.py:16-38` — installs **19 internal console scripts** (`miniproto-bench-*`, `miniproto-docs*`, `miniproto-release-*`, `miniproto-schema-*`, etc.) into end users' `bin/`/`Scripts/`, even though `tools/schema/generate.py:39`, `tools/schema/update.py:35`, `tools/docs/__main__.py:19`, and `tools/bench/benchmark_matrix.py:259` compute `_REPO_ROOT = Path(__file__).resolve().parents[2]` (pointing into `site-packages/`) or hardcode `"tools/bench/benchmark_live_media_limit.py"`, so they cannot work outside a source checkout.
- **Impact:** Global `import tools` namespace collisions for downstream users, ~34% unnecessary wheel size on every platform, and 19 broken/internal executables installed into user environments.
- **Effort:** M | **Risk:** MED (requires updating `pyproject.toml`, `_cli.py`, `release_check.py`, `build-wheels.yml`, `ci.yml`, `docs.yml`, `live-media-bench.yml`, and CLI tests) | **Confidence:** HIGH
- **Fix sketch:** Restrict `[tool.maturin] include` to `format = ["sdist"]` (or omit `tools/` from wheels entirely), remove internal dev/bench/docs/release entries from `[project.scripts]` and `_cli.py`, invoke repo tools via `uv run python -m tools.<...>` in workflows/docs, and update wheel smoke checks in `build-wheels.yml` and `release_check.py`.

### [PKG-02] Overly tight `~=X.Y.Z` patch pins in runtime `dependencies`

- **Evidence:** `pyproject.toml:29-31` — `"cryptography~=50.0.2; ..."`, `"uvloop~=0.23.0; ..."`, `"winloop~=0.8.4; ..."`.
- **Impact:** In PEP 440, `~=50.0.2` restricts installs to `==50.0.*`, blocking downstream users from upgrading to `cryptography 50.1+` (including security fixes) or newer minor versions of `uvloop`/`winloop` and causing resolver conflicts with other packages.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Relax `[project].dependencies` to lower-bounded or major-capped ranges (e.g., `cryptography>=50.0.2`, `uvloop>=0.23.0`, `winloop>=0.8.4`) while keeping exact locking in `uv.lock`.

---

## Dead, Redundant & Conflicting Code

### [DEBT-01] Dead Rust exports, unused PyO3 feature, and Cargo release-profile hazards

- **Evidence:**
  - `src/miniproto/crypto/native.py:446-484` vs `535-1290` — **11 Rust `#[pyfunction]` exports** (`sha1_digest`, `sha256_digest`, `mtproto_auth_key_id`, `mtproto_message_key`, `xor_bytes`, `tl_encode_int`, `tl_encode_uint`, `tl_encode_long`, `tl_encode_int128`, `tl_encode_int256`, `tl_encode_double`) are compiled, exported, and checked in `_REQUIRED_NATIVE_NAMES`, yet `crypto/native.py` unconditionally bypasses all 11 to `_fallback_impl`.
  - `rust/miniproto/Cargo.toml:25` — enables `pyo3` feature `"experimental-async"` with zero uses anywhere in `rust/miniproto/src/`.
  - `Cargo.toml:7-12` — `[profile.release]` sets both `lto = "fat"` and `incremental = true` (Cargo disables incremental compilation under fat LTO), and keeps `panic = "abort"` (killing the entire host Python process on any Rust panic instead of unwinding into a Python `PanicException`, as also noted in `docs/THOUGHTS.md:10`).
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Remove `"experimental-async"` from `rust/miniproto/Cargo.toml`, remove `incremental = true` from `Cargo.toml` (and make an explicit decision on `panic = "unwind"` vs `"abort"`), and prune the 11 bypassed `#[pyfunction]` exports (retaining internal `*_raw` helpers where used by Rust).

### [DEBT-02] Dead Python helpers, duplicated loaders, `asyncio.shield()` drift, and oversized `client.py`

- **Evidence:**
  - `src/miniproto/media/cdn.py:150-208` — `verify_cdn_part` has zero callers or tests anywhere in the repo.
  - `src/miniproto/peers.py:813-832, 886-898` — `_resolve_numeric_peer_from_record` and `_select_entry_by_id` are unused dead helpers.
  - `src/miniproto/tl/codec.py:16, 409-413` — `_constructor_class_cache` wraps `_constructor_maps()`, which is already an `@cache`-d `dict`.
  - `src/miniproto/auth/service.py:315-378` — duplicates `_session_record_from_payload` / `_record_from_legacy_mapping` / `_looks_like_phase2_record` from `src/miniproto/invoke.py:476, 747-783`.
  - `src/miniproto/client.py:218, 248, 286` — `_complete_storage_operation`, `_complete_migration_cleanup`, and `_cleanup_auxiliary_download_client` still use `while not done: await asyncio.shield(...)`, drifting from the settled `asyncio.wait()` convention in `docs/THOUGHTS.md:120` and `client.py:1256, 1265, 1296`. `client.py` itself is 3,730+ lines mixing storage caching, RPC invocation, DC migration, messaging, media pools, CDN auth, and multi-session orchestration.
  - `tools/bench/benchmark_native_fallback_crypto.py:402-411, 495-507, 535-558` — 4 unused helpers (`_call_tl_vector`, `_tl_vector`, `_format_single`, `_format_comparison`); `tools/schema/update.py:921-929` — unused `_extract_schema_layer`.
  - `tools/docs/__main__.py:575-577` — parses every Python file in `src/` and `tools/` twice via `ast.parse` across two sequential audit passes.
  - `tools/schema/generate.py:820-852` — every one of the 96 generated shard files unconditionally imports all 26 codec symbols (forcing `F401` ignore in `pyproject.toml:101-102`).
  - `src/miniproto/session/strings.py:41-43, 206-216` — pins `_SCRYPT_N = 2**14` (16 MiB) and rejects any other `kdf_n`/`kdf_r`/`kdf_p` on decode, blocking forward-compatible cost increases; `src/miniproto/auth/bootstrap.py:19-39` embeds only one production RSA key and one test RSA key with no rotation fallbacks.
  - `tests/support/__init__.py:1` — orphaned 1-line empty package; `docs-site/src/components/PageFrame.astro:1-9` — no-op pass-through override.
- **Effort:** S–M | **Risk:** LOW | **Confidence:** HIGH

---

## CI & Workflow Hygiene

### [CI-01] CI workflow gaps, redundant jobs, and 24-runner PR overhead

- **Evidence:**
  - `.github/workflows/ci.yml:3-6` — `pull_request: types: [ready_for_review, synchronize]` omits `opened` and `reopened`, so newly opened non-draft PRs do not trigger CI until another push.
  - `.github/workflows/ci.yml:47-48, 112-121` — runs `ruff check .` and installs `rustfmt`, yet **never runs `uv run ruff format --check .` or `cargo fmt --check`**. Verified live: `ruff format --check .` currently fails on `master` for `tools/ci_summary.py` (6 lines) and `tools/release_artifacts.py` (line 677).
  - `.github/workflows/ci.yml:59-105` — `free-threaded` job duplicates `3.14t` and `3.15t` already tested with `PYTHON_GIL: "0"` in the `python` matrix (`lines 24, 29`), wasting two Rust release builds per run.
  - `.github/workflows/ci.yml:125-272` — `benchmark-smoke` spawns **24 runners** (4 Pythons × 6 OS/arch) on every PR commit and runs `benchmark_runtime_paths` with a hard wall-clock `ratio < 20.0` assertion (`tools/bench/benchmark_runtime_paths.py:441-442`) whose plain-text output is ignored by `tools/ci_summary.py:114-142`.
  - `.github/workflows/docs.yml:3-6, 20` — `if: github.event_name != 'pull_request' || ...` is dead code because `on:` only has `push` and `workflow_dispatch`.
  - `.github/workflows/live-media-bench.yml:48-51` — declares `inputs.peer` but never uses it anywhere in the workflow.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Add `opened` and `reopened` to `ci.yml` PR triggers; add `uv run ruff format --check .` and `cargo fmt --all -- --check`; format `tools/ci_summary.py` and `tools/release_artifacts.py`; fold the GIL check into the `python` matrix; restrict the 24-cell `benchmark-smoke` matrix to `push`/`workflow_dispatch` (keeping one Linux smoke check on PRs) and drop the noisy wall-clock gate; remove dead `docs.yml` condition and wire or delete `live-media-bench.yml`'s `inputs.peer`.

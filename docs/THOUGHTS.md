# THOUGHTS — Things Heard, Observed, Unclear, Guessed, Hacked, Tracked or Suspected : A living document about non-trivial details

This document will serve as a scratchpad for things encountered during development.  
You will find here notes about undocumented stuff, questions about implementation, random ideas that don't fit quite yet the PLAN, ...  
Developpers and Agents alike can write here freely so knowledge never gets lost. Some things can stay in a conversation, in an LLM inner Chain-of-Thoughts, in reasoning, ... but what if we start a new thread ? Everything gets lost. `THOUGHTS.md` fixes that, by providing a persistent, searchable record of non-trivial details that Agents and Developpers can write into and refer to.  
Information already present elsewhere (README, AGENTS, PLAN, PROGRESS, plans folder, docs, code & comments, ...) shouldn't be duplicated here.

## 2026-07-06 — Claude Fable 5 Max — Zed — "Read-only review"

- PyO3 + `panic = "abort"` in the workspace release profile: PyO3 normally converts Rust panics into Python exceptions via unwinding; with abort, any native panic kills the entire host process. For a library embedded in user servers this is a robustness decision that deserves an explicit choice, not a leftover. Also `incremental = true` alongside `lto = "fat"` is dead weight — cargo disables incremental under LTO.

## 2026-07-09 - EDM115 - "Download speed improvements"

Currently, uploads are -/+ on-par with top libs but downloads are 3x worst.  
Before I can actually come up with a fix for that, I had an idea.  
Every user can open multiple sessions, right ? (ex phone and laptop). Bots too afaik.  
Wouldn't it be possible to just split the download across multiple sessions ? The sole requirements is to see if FloodWait's are correlated to a session or account and to which degree (ex being rate-limited on session1 doesn't auto rate-limit you on session2 but increases your likelihood so you don't just open 400 sessions at once).  
Since we download a file in chunks, we could just create a pool of multiple sessions (workers). We would need to check first the file size, for ex a file < 100 MiB might not require more than 1 session but a 2 GiB might benefit from 4, idk.  
Then, we have the queue of all chunks. Let's say we have 3 sessions in the pool. We split equally the chunks to all 3 sessions. There's actually 2 sub-queues : one that is the worker's immediate pool that it can grab into, containing let's say 25 chunks and a secondary pool with the rest of its work, planned for later. We would also need to know if requesting non-contiguous chunks is worst in perf than same-block chunks (read : do we randomize the queue or keep it sorted).  
Then, there's an orchestrator that distributes the content of the secondary queue into the worker's primary queues as they ingest and complete work. It monitors for FloodWait's and pauses the primary queue ingestion when a worker encounters it and moves parts of its secondary queue equally to other's secondary queues to level the work time across all workers.
When worker2 have no more work left in the secondary queue and worker1 is in rate-limit, any task of worker1's secondary queue can be split equally by time it'll take on other worker's secondary queues. If worker2 have no more tasks at all, it can ingest remaining tasks from all other queues given that it doesn't perform worse than potential non-contiguous blocks penalties.  
Uploads will probably never benefit from this as I don't believe you can upload chunks of the same file from multiple sessions.  
This behavior wouldn't be the default but rather an option that users can toggle on or not.

```text
┌────────────────────────────── Optional multi-session download ───────────────────────────────┐
│                                                                                              │
│  Large file                                                                                  │
│  ┌────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │ [00][01][02][03][04][05][06][07][08][09][10][11][12][13][14][15][16][17] ... [NN]      │  │
│  └────────────────────────────────────────────────────────────────────────────────────────┘  │
│                                           │                                                  │
│                                           ▼                                                  │
│                                ┌────────────────────┐                                        │
│                                │    Orchestrator    │                                        │
│                                │ split / monitor /  │                                        │
│                                │ refill / rebalance │                                        │
│                                └─────────┬──────────┘                                        │
│             ┌────────────────────────────┼────────────────────────────┐                      │
│             ▼                            ▼                            ▼                      │
│  ┌──────────────────────┐     ┌──────────────────────┐     ┌──────────────────────┐          │
│  │ Session A            │     │ Session B            │     │ Session C            │          │
│  │                      │     │                      │     │                      │          │
│  │ now:   [00][01][02]  │     │ now:   [06][07][08]  │     │ now:   [12][13][14]  │          │
│  │ later: [03][04][05]  │     │ later: [09][10][11]  │     │ later: [15][16][17]  │          │
│  │                      │     │                      │     │                      │          │
│  │ status: downloading  │     │ status: downloading  │     │ status: downloading  │          │
│  └──────────┬───────────┘     └──────────┬───────────┘     └──────────┬───────────┘          │
│             │                            │                            │                      │
│             ▼                            ▼                            ▼                      │
│        ┌─────────┐                  ┌─────────┐                  ┌─────────┐                 │
│        │ chunks  │                  │ chunks  │                  │ chunks  │                 │
│        └────┬────┘                  └────┬────┘                  └────┬────┘                 │
│             │                            │                            │                      │
│             └──────────────┬─────────────┴─────────────┬──────────────┘                      │
│                            ▼                           ▼                                     │
│                  ┌────────────────────────────────────────┐                                  │
│                  │             Final assembler            │                                  │
│                  │       place chunks back by offset      │                                  │
│                  └────────────────────┬───────────────────┘                                  │
│                                       ▼                                                      │
│                              ┌─────────────────┐                                             │
│                              │ Downloaded file │                                             │
│                              └─────────────────┘                                             │
│                                                                                              │
│  Example disturbance:                                                                        │
│    Session B hits FloodWait                                                                  │
│              │                                                                               │
│              ▼                                                                               │
│        ┌───────────┐                                                                         │
│        │ B paused  │                                                                         │
│        └─────┬─────┘                                                                         │
│              │                                                                               │
│              └──────────► Orchestrator shifts B's remaining work to A/C when beneficial      │
│                                                                                              │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

Status (verified 2026-08-18): Implemented as opt-in `Client.download_media(..., multi_session=True)` for complete known-size bot downloads with measured 1/2/4-session thresholds; user accounts and unsupported storage fall back to the normal single-session path.

## 2026-08-14 — GPT-5.6 Sol Ultra — Codex — "Manual wheel builds"

- Import-time binding of the selected session-crypto callables was implemented and remeasured with the same warmed, interleaved five-run Windows benchmark, then reverted: it did not improve the selected 1 KiB medians and was noisily worse in several larger/session cases. Keep the simple per-call capability selection unless representative cross-platform evidence demonstrates a real improvement.

## 2026-08-19 — GPT-5.6 Sol — Codex — "CI failure diagnosis"

- Starlight's default search shortcut can open its dialog before Pagefind has asynchronously inserted the search input: the upstream handler calls `querySelector('input')?.focus()` only once, so a sufficiently cold load leaves the later-created input unfocused. Browser acceptance should continue exercising the immediate `Ctrl+K` path; the component integration must focus an input that arrives after the dialog opens rather than hiding the race with a test-only wait.
- The base wheel intentionally excludes documentation-only dependencies, so even `--help` for an installed documentation console script must not cross an eager import boundary into Griffe or another docs extra. Keep `tools.docs` package initialization dependency-free and verify installed entry-point help from an isolated wheel environment rather than only from the development environment.

## 2026-08-19 — GPT-5.6 Sol — Codex — "Release packaging boundary"

- A release must build the Cargo source package exactly once, attest every wheel plus the Python sdist and `.crate` and publish only from a separate run-ID-driven workflow after verifying the source run, commit, version, checksums and attestations. For now the crates.io package is the PyO3 accelerator published for provenance and version parity; direct `use miniproto_native::...` consumption is explicitly deferred until its Rust API and packaging contract are designed.

## 2026-08-20 — GPT-5.6 Sol — Codex — "Independent protocol review triage"

- Do not add a strict incoming-envelope salt equality check as an isolated hardening change: valid MTProto salt transitions require a current/previous-salt acceptance model, so comparing only against the current stored salt can reject legitimate traffic. Message-key authentication already protects the envelope; revisit this only with an explicit salt-history design.
- Telegram CDN redirects cross two trust and routing boundaries: `upload.getCdnFile` goes to `redirect.dc_id`, while reupload and authoritative hash RPCs stay on the origin DC. Precise or finite ranges must be expanded to legal CDN/hash intervals, verified completely, then sliced for the caller; relaxing the hash check is not an acceptable fix.

## 2026-10-13 - EDM115 - "Alpha 0.1.0 preparation rules"

- Treat PR #4 as preparation for the first public alpha, `0.1.0`, even where earlier work calls it "v1". Breaking changes are accepted when specified, performance remains the primary goal, and claims need evidence from the current implementation or authoritative upstream sources
- Work in reviewable chunks that each cover one or several related tasks. Complete and validate one chunk, then stop for my review and propose a Conventional Commits message before starting the next chunk
- Use an orchestrator to delegate and check the work. Spawn fresh subagents with `fork_turns="none"`, use `gpt-6.1-sol` with `xhigh` reasoning for normal work, `gpt-6-luna` with `max` reasoning for mundane work such as prose rewriting, and `gpt-6-astra` with `xhigh` reasoning for extra complex work
- Keep Git commands read-only. I handle staging, commits and other Git mutations, preserve my staged changes, and do not create worktrees unless I explicitly request them
- Refresh dependencies across uv, Cargo, pnpm, Docker and GitHub Actions. Read upstream release notes for each upgrade, including changes between the previous and selected versions, and make any compatibility changes the notes and current code require
- Keep TypeScript on the latest version of major 6 while major 7 breaks our tooling. Keep pnpm on the latest released version of major 11 because I consider its major 12 Rust rewrite too buggy for this project
- The project is still in development, bump the crate's `rust-version` minimum alongside the latest stable Rust toolchain used in CI
- Specify only the Node.js major, currently `26`, including the `.node-version` files and package engine. Keep the Docker tags `node:26-alpine`, `alpine:3` and `nginxinc/nginx-unprivileged:stable-alpine` so routine upstream patch releases do not require Dockerfile edits
- Declare the selected pnpm version in `docs-site/package.json`. Do not pin a version in the Docker `wget` installer, pnpm selects the project's declared package-manager version for project commands
- Use published GitHub Action references instead of SHA pins. `astral-sh/setup-uv` publishes `X.Y.Z` tags, so do not invent a major-only alias for it
- Refresh the Telegram schema to its latest version, regenerate its outputs and adjust tests when the changed behavior requires it
- Verify our release and performance claims. Audit tests with `discriminating-testing`, keep checks that distinguish intended behavior from plausible bugs, and remove useless assertions such as matching arbitrary source text
- Review documentation in code, generated site documentation, handwritten site pages, the README and the other project documents for correctness and comprehensible prose. Use writing skills such as `stop-slop`, and remove stale references such as the brand identity poll when the documentation chunk starts
- Do not wrap lines to a fixed width, keep content that belongs on one line on one line, use colons or commas instead of semicolons, and omit the final dot from a single-sentence comment. Use two trailing spaces for Markdown hard line breaks instead of empty paragraph lines, preserve existing formatter-added spacing around headings and code blocks, and do not add that spacing manually
- Use PowerShell 7 and project Python through `uv`, avoid an outdated system Python, and prefer plain `uv run` for developer commands. Retry failed sandbox commands in the authorized host shell, use the actual executable there when WinGet links are broken, and consult memory when blocked
- At the end of all chunks, prepare a thorough checklist of the remaining checks before merging to `master`. A thorough adversarial code review followed by a security review will happen after all these changes

## 2026-10-13 — GPT-6 — Codex — "Alpha 0.1.0 preparation"

- Layer 230 adds `Username.deletable` and `Username.expired`, but the [official constructor page](https://core.telegram.org/constructor/username) still documents the Layer 225 shape with only `editable` and `active`. Keep peer selection based on `active` until authoritative behavior is documented, a field name alone is insufficient evidence for a filtering change
- The user combined claims verification and the test audit into one review/commit boundary: report the completed claims findings, continue with test simplification, then stop before the documentation rewrite chunk
- The README and installation docs describe the intended published `0.1.0` and `master` state, preserve bare `uv add miniproto` and the requested backup wording. Use `zsh` for POSIX shell examples and retain `pwsh`/`powershell` for PowerShell syntax
- Keep benchmark reports tied to their actual native artifact and retain failed samples alongside any passing repeat, a later rebuild or a passing repeat cannot retroactively validate an earlier measurement
- Cancellation protection composes across transfer owners: a child progress callback can remain interruptible in isolation but become protected when a parent waits for the whole child during cleanup. Multi-session failure cleanup stops new aggregate callbacks before cancelling and joining workers, then joins any running assembly before removing part files and disconnecting auxiliary clients. Preserve that ordering when changing either owner, `tests/test_media_download.py` and `tests/test_multi_session_download.py` cover their interaction
- In the inspected Python 3.14 runtime, cancelling an `asyncio.shield()` wrapper can install a callback that invokes the loop exception handler when its retained inner task later fails, even after another owner consumes that exception. For worker groups, assembly and cleanup tasks that are already retained and explicitly joined, use cancellation-neutral `asyncio.wait()` followed by result retrieval. Do not restore the abandoned shield-wrapper pattern, the cancellation-plus-later-failure regressions in `tests/test_media_download.py` and `tests/test_multi_session_download.py` distinguish this case from ordinary cancellation

## 2026-11-30 — GPT-6 — Codex — "0.1.1 release refresh"

- On Windows, the full Layer 234 Astro 7.4.13 build with Node 26.13.1 hit V8 `Zone Allocation failed` during static entrypoint compilation both inside and outside the sandbox. The same forced build passed outside the sandbox with `NODE_OPTIONS=--max-old-space-size=1792 --max-semi-space-size=8` and `RAYON_NUM_THREADS=2`. All seven Playwright tests and the static link and Pagefind checks passed with that artifact. The two settings were tested together
- The mocked publication tests launch Git for Windows Bash, which can fail inside the Windows sandbox at `NtCreateDirectoryObject` before any test script runs. The CLI contract test also resolves the installed entry point on `PATH`. The full suite passed from the authorized host shell with `.venv/Scripts` on `PATH` and the live Telegram flags disabled
- When diagnosing Documentation workflow drift, compare the full Rust nightly build and `cargo-docs-md` version with the runner. An already-installed local `+nightly` can pass byte-for-byte freshness while CI uses a newer build. In run `46394420951`, the November 29 compiler build exposed non-public imports that the October 22 local build omitted
- The Windows heap settings above still crashed on Ubuntu 26.04 in run `46403730162`. The matched Node 26.13.1 Linux stack resolves to V8's `FastJsonStringifier`, and stringifying Astro’s actual 138,987,058-character content store reproduced the crash locally. Keep `experimental.collectionStorage: "chunked"` while affected Node builds are supported because heap settings cannot raise the fast path’s per-allocation limit
- Before dispatching publication with the built-in `GITHUB_TOKEN`, compare `.github/workflows/` at the attested build SHA with the current default branch. A differing workflow file can require permission to write workflows, which the built-in token cannot receive. Publish run `46409228031` verified build `46403750328` attempt 2 and then hit GitHub’s 403 because the docs workflow differed between the attested `dedfbe7` and current `master` at `9466e7b`. A fresh branch-tip candidate was safe here because there was no tag, draft, or registry publication. [GitHub release API](https://docs.github.com/en/rest/releases/releases#create-a-release)

## 2026-11-30 — GPT-6 — Codex — "0.2.0 audit follow-up"

- The November audit attributed `peer_cache_10k_update` to SQLite. Its fixture in `tools/bench/benchmark_runtime_paths.py` uses in-memory storage. When deciding whether to change the SQLite layout, time the same typed mutation directly against each backend. Also distinguish the cost of rebuilding the session snapshot from the reported index reconciliation time
- On Windows a running test process can keep the checkout’s `.pyd` mapped across a native rebuild. Validate the new wheel in an isolated environment, then compare its extension digest with the checkout binary before using fresh-process parity results. When an ordinary overwrite failed here, `System.IO.File.Replace` installed the verified binary and preserved the old one under `.tmp/`. Already-running interpreters still used the old binary

# AI Agents guidelines

- `miniproto` has been public since `0.1.0`. Breaking changes during alpha are accepted, document their impact and migration in `CHANGELOG.md`
- Performance is the absolute key in this project, speedups are the primary goal
- The main developer (`EDM115`) might be wrong. AI Agents might be wrong. Authoritative sources are either official Telegram documentations or to some extend other referenced projects.
- Do not add tests that validate something else than intended behavior, ex checking if a file contains exactly these words
- Group related tests in the existing files for their feature or component, do not create test files named after a review, finding number, or other temporary context, create a new file only when no existing file fits and give it a descriptive feature or category name
- Keep both Rust and Python implementations exposed even when the default path favors one backend. Benchmark the dispatch choice and test the two implementations against the same behavior
- Commit the full generated reference alongside its sources. Keep schema provenance in machine-readable metadata and mention the supported layer where readers check compatibility. Derive tests from the pinned schema unless a particular historical wire format is the behavior under test
- Use `docs-site/src/assets/brand/source-mark.svg` as the released mark and regenerate its derivatives with `pnpm --dir docs-site brand:build`. Keep release and schema numbers out of the artwork
- Keep benchmarks that answer different performance questions. Compare equivalent workloads and state what each measurement includes
- Keep runtime dependency pins narrow and refresh them regularly. Put checkout-only commands in Poe the Poet tasks and their tooling dependencies in the `dev` or `docs` dependency group. Write checkout sync examples with `uv sync --group docs` and use plain `uv run` afterward
- PRs stay in draft during development. CI runs on `ready_for_review` and `synchronize` for ready PRs to conserve the monthly runner quota. Run formatters locally and build docs on push or manual dispatch
- Use major tags for actions, Docker images and Node versions (except `astral-sh/setup-uv`, which does not provide major tags)

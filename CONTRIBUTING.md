# Contributing

## Local Tooling

- Use `uv` for Python environments and dependency resolution
- Use `ruff` for Python formatting and linting
- Use `ty` for type checking
- Use Cargo, `cargo fmt`, `cargo clippy` and `cargo test` for Rust
- Use Oxfmt for supported documentation-site files, Oxlint for the site's maintained `.ts` sources and `astro check` for Astro templates/content

## Expected Checks

Run the narrow checks for your change first, then the full release acceptance set when the protocol surface grows: `uv run ruff format --check .`, `uv run ruff check .`, `uv run ty check`, `uv run pytest tests`, `cargo fmt --check`, `cargo clippy --all-targets --all-features -- -D warnings` and `cargo test --all-features`.

## Pull Requests

Open pull requests as drafts. Mark a PR ready for review to start CI. Later pushes rerun CI while the PR is ready. Return it to draft for another round of development. The documentation workflow builds on pushes to `master` and on manual dispatch. Only `master` can deploy the site.  
Maintainers can manually dispatch the Pullfrog GitHub App with a prompt. The workflow uses OIDC to identify the dispatched job to the app. Its repository access follows the app installation's permissions.

## Command Reference

Use [docs/project/development.md](docs/project/development.md) as the canonical local command reference for dependency sync, linting, formatting, testing, building and publishing.

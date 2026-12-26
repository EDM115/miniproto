# miniproto examples

Each Python file is a standalone program. Run a demo without Telegram credentials, then open the source to see how to supply a real session or bot token.

```sh
uv sync --group docs
uv run python examples/saved_links.py --demo
uv run python examples/release_notifier.py --demo
uv run python examples/status_bot.py --demo
uv run python examples/checklist_bot.py --demo
uv run python examples/media_archive.py --demo
```

| Example                                 | What to try                                                                                | Live requirements                                             |
| --------------------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------- |
| [Saved links](saved_links.py)           | Extract visible URLs after emoji and hidden link destinations, then deduplicate the output | Existing user session                                         |
| [Release notifier](release_notifier.py) | Preview a GitHub announcement and derive a stable ID for CI retries                        | Bot with posting permission and an explicit `--send @channel` |
| [Status bot](status_bot.py)             | Show one operator whether a local health check is stale                                    | Bot, operator ID and a JSON report                            |
| [Checklist bot](checklist_bot.py)       | Store tasks in SQLite, complete one through a button and export the list                   | Bot and owner ID                                              |
| [Media archive](media_archive.py)       | Recover from a failed transfer, verify local files and resume a batch of downloads         | Existing user session and a private output directory          |

The [examples guide](../docs/recipes/examples.md) has commands, environment variables and output formats. The [checklist tutorial](../docs/tutorial/index.md) walks through a complete bot. Treat sessions, exported URLs, attachments and local databases as private.  
The separate [benchmark kit](benchmarks/README.md) includes the scripts behind the performance charts. Use `uv run poe bench-clients` from the checkout root to keep its dependencies and generated files under `.tmp/`.

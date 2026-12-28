# Python examples

Source: https://edm115.github.io/miniproto/recipes/examples/

Each example is a single Python file. Use the download links below or start in the [examples directory](https://github.com/EDM115/miniproto/tree/master/examples). Every `--demo` runs offline with synthetic data. From the repository root, prepare the environment once.

```sh
uv sync --group docs
```

For a standalone download, install miniproto in your own project and use the path where you saved the script. Check each program's `--help` before connecting.  
Live runs read `MINIPROTO_API_ID` and `MINIPROTO_API_HASH` from the process environment. Bots also read `MINIPROTO_BOT_TOKEN`. Encrypted session files require `MINIPROTO_SESSION_KEY`. Use a separate file for each account and run one client at a time against that file. See [authentication](https://edm115.github.io/miniproto/start/authentication.md) to create a user session. These scripts do not load a local `.env` file.

## Export the links in Saved Messages

[Download saved_links.py](https://edm115.github.io/miniproto/examples/saved_links.py)  
Telegram gives text offsets in UTF-16 code units. A single emoji before a link can put a Python slice one character off. The demo reads a URL after a baguette emoji, then finds the same URL under a text label and a second link to a video.

```sh
uv run python examples/saved_links.py --demo
```

To read a signed-in user account, pass its session file. The command below exports the newest occurrence of each distinct HTTP or HTTPS link in the most recent 200 messages. Each JSON line contains `message_id`, `saved_at` and `url`. Use `--after 42` to skip message 42 and all earlier messages.

```sh
uv run python examples/saved_links.py --session .tmp/user.session.sqlite --limit 200 > .tmp/links.jsonl
```

The script never opens the URLs. Query strings and fragments are preserved. The output is plaintext and can include private links.

## Announce a release from CI

[Download release_notifier.py](https://edm115.github.io/miniproto/examples/release_notifier.py)  
Start with a local preview using the repository and release tag from your build. No credentials are needed.

```sh
uv run python examples/release_notifier.py --repo example/bread-timer --tag v1.2.0
```

Adding `--send @your_channel` signs in the bot with an in-memory session and posts the announcement. The destination must resolve to a public channel or supergroup where the bot can post.  
The script derives a nonzero signed `random_id` from the destination, repository and tag. Retrying the same job preserves that ID. Telegram may already have accepted a send whose reply never arrived. Check the channel before retrying an ambiguous result. See [the retry example](https://edm115.github.io/miniproto/blog/retry-safety.md).

## Check a service from a private chat

[Download status_bot.py](https://edm115.github.io/miniproto/examples/status_bot.py)  
Have your monitoring job write a report like this to `.tmp/health.json`, with the time of its most recent check. It can replace the file atomically on every run.

```json
{"service": "Build queue", "state": "healthy", "checked_at": "2026-08-24T10:30:00Z"}
```

The bot understands `healthy`, `degraded` and `down`. It marks checks at least five minutes old as stale. Only the configured user can request a report by sending `/status` in a private chat. Forwarded commands, bot-generated commands and group messages are ignored. Extra fields and error traces stay on the host.

```sh
uv run python examples/status_bot.py --demo
uv run python examples/status_bot.py --serve .tmp/health.json --owner 12345678 --session .tmp/status.session.sqlite
```

Replace the sample owner ID with your numeric Telegram user ID. The second command connects to Telegram and waits for commands.

## Build a checklist with inline buttons

[Download checklist_bot.py](https://edm115.github.io/miniproto/examples/checklist_bot.py)  
The [interactive tutorial](https://edm115.github.io/miniproto/tutorial.md) follows a private task list from the first command to deployment. The local demo uses a temporary database and serializes the inline keyboard.

```sh
uv run python examples/checklist_bot.py --demo
```

## Resume an interrupted media archive

[Download media_archive.py](https://edm115.github.io/miniproto/examples/media_archive.py)  
The archive demo sends synthetic file replies through the real downloader. It deliberately cuts one reply short, closes the archive and opens it again.

```sh
uv run python examples/media_archive.py --demo
```

| Pass        | Files saved | Reused attachments | Skipped | Failed |
| ----------- | ----------: | -----------------: | ------: | -----: |
| Initial run |           1 |                  1 |       1 |      1 |
| Restart     |           1 |                  2 |       1 |      0 |

For a real export, choose one chat whose media you have permission to keep. This example reads Saved Messages. You can also specify a public username or a negative dialog ID. Choose an empty private output directory.

```sh
uv run python examples/media_archive.py --chat me --session .tmp/user.session.sqlite --output .tmp/archive --limit 100 --jobs 3 --max-mib 512
```

The archive keeps files under `files/` and records their local digests, message IDs and progress in `archive.sqlite`. Both are plaintext. Treat downloaded files as untrusted. The script skips protected and expiring media, unknown sizes and files over the limit.  
On interruption, rerun the same command. Completed files are checked against their recorded SHA-256 digests. A partial file starts over. The next batch starts only after all eligible items in the current batch are safe. The archive checks the account and chat so a restart cannot mix two conversations.  
Once a scan finishes, a new run starts at the newest message. A message edit or deletion on Telegram does not delete old files from this local archive. See [the media guide](https://edm115.github.io/miniproto/guides/media.md) for concurrency and memory limits.

## Reproduce the benchmark charts

The [benchmark source](https://github.com/EDM115/miniproto/tree/master/examples/benchmarks) is a separate project under `examples/benchmarks/`. Its runner creates isolated environments for the other libraries. Follow [the comparison guide](https://edm115.github.io/miniproto/guides/performance-and-benchmarks.md#reproduce-the-client-comparison) to run the short validation stream or the full 89,000-message workload.

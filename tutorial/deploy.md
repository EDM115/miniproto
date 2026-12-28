# 8. Run it reliably

Source: https://edm115.github.io/miniproto/tutorial/deploy/

The bot is ready for a supervised run with test data. miniproto is in alpha. The sample is deliberately small and single-user. Before entrusting it with anything important, decide what loss you can tolerate, who can read the stored data and how you'll notice failures.

## Give one process one directory

Use a dedicated operating-system account, a persistent working directory and a secret manager. Keep the bot token, API credentials, owner ID and session key available across restarts. On a host with multiple bots, assign each one a different directory and session key.  
Run the following command from the folder with the Python project and example. It assumes the process manager supplies the environment and that you've already installed the pinned dependencies.

```sh
uv run --frozen python checklist_bot.py
```

Use a supervisor that starts just one copy and backs off after repeated failures. Configure an interrupt signal such as SIGINT for a graceful stop on Unix. The top-level runner handles Ctrl+C, and leaving the client context closes the connections. Allow time for database and network cleanup.

## Protect the right files

| Data                        | Handling                                                                                                                                                |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.checklist/session.sqlite` | Encrypted Telegram authorization and state. Keep backups private and the key separate. Never run two instances using the same login.                    |
| `.checklist/tasks.sqlite`   | Plaintext task labels and IDs. Protect the volume, restrict access and plan deletion. Use a consistent SQLite backup or stop the writer before copying. |
| `.env`                      | Local development secrets. Exclude from Git, container builds, crash reports and logs.                                                                  |
| `checklist.txt`             | A separate document in Telegram and possibly on a device. Manage its retention independently.                                                           |

Before opening the bot to other people, design consent, encryption, per-user access, rate limits and data deletion for your own application. Read [Telegram's bot developer terms](https://telegram.org/tos/bot-developers). Replacing the owner check with an always-true condition would expose everyone's tasks.

## Handle pressure and errors

The example chooses `update_queue_overflow="wait"`. When the intake queue fills, the producer waits. A slow handler can delay a callback answer, so keep work short. For a busy application, record a durable job and return promptly. Bound the worker queue too.  
`FloodWait.seconds` is the delay requested by Telegram. The sample records the duration and leaves the next action to you. Honor it. A transient failure after a write can be ambiguous, so check `/list` before repeating the command. The sample logs error classes and durations without printing update payloads.  
Watch for repeated reconnects, task exceptions, sustained handler latency and unexpected account IDs. [Observability](https://edm115.github.io/miniproto/guides/observability.md) explains the hooks and their limits.

## Make a recovery plan

- **The bot is silent.** Check the terminal, the working directory, the owner ID and whether you left `--identify` running. Send a new private message after `Ready`.
- **The key fails.** Stop, preserve the database and restore the correct key. A replacement random key cannot unlock an existing session.
- **A token or session leaked.** Stop the bot, revoke the affected access through Telegram, rotate the compromised secrets and use a fresh session. Treat session material independently from the token.
- **You want to change the program.** Keep [the offline exercises](https://edm115.github.io/miniproto/tutorial/testing.md), test with a dedicated account, then stop the old process before starting the new one.

## Where to go next

Read [the complete program](https://edm115.github.io/miniproto/tutorial/source.md), try [your first raw request](https://edm115.github.io/miniproto/start/raw-api.md), or learn [how the update path changed](https://edm115.github.io/miniproto/blog/peer-cache.md). For a real service, review the [operating guide](https://edm115.github.io/miniproto/guides/production-operation.md) and [protocol coverage](https://edm115.github.io/miniproto/concepts/protocol-coverage.md).

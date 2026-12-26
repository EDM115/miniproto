---
title: Troubleshooting
description: Recover from common configuration, update, proxy, loop, native and gated-test failures without exposing credentials.
slug: /guides/troubleshooting
generated: false
---

Start with the failed operation. Keep only redacted context such as the error type, operation, configured timeout or queue policy, and whether the run used a fake/local or credentialed environment. Do not attach session files, strings, auth keys, passphrases, API hashes, bot tokens or proxy URLs with credentials to an issue.

| Symptom                                              | Likely cause                                                                                                 | Recovery                                                                                                                                                                                                             |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Client construction rejects session storage          | A durable default storage needs a session-encryption key at construction time.                               | Configure the documented key source before constructing the client or use `InMemorySessionStorage` only for intentionally throwaway state. See [session storage and credential handling](./session-security.md).     |
| Session import raises `ConnectionError`              | The destination client is connected.                                                                         | Disconnect it and import into a disconnected client. Do not replace live state in place.                                                                                                                             |
| Session import raises `ValueError`                   | Target storage is nonempty or Pyrogram metadata conflicts with the client API ID, test mode or account kind. | Inspect the target and source configuration. Use `replace=True` or `allow_mismatch=True` only after a deliberate migration decision. See [string-session migration](./session-security.md#portable-session-strings). |
| `asyncio.QueueFull` during updates                   | The configured raw or public update queue reached its bound.                                                 | Reduce handler latency, add application-owned workers, increase capacity from measured demand or deliberately choose a documented drop policy. See [updates and recovery](./updates.md).                             |
| Update consumer waits during shutdown                | The update iterator has no end-of-stream sentinel.                                                           | Cancel the application task consuming `iter_updates()`, then disconnect the client.                                                                                                                                  |
| Proxy connection/validation error                    | Proxy URL syntax or the proxy path itself failed.                                                            | Verify scheme, host, port, credentials and target reachability without logging the URL. Keep primary and media DC behavior separate while diagnosing. See [proxies and datacenters](./proxies-and-datacenters.md).   |
| `event_loop.run(...)` says a loop is already running | The host already owns an asyncio loop.                                                                       | Await client work from that loop. Reserve `event_loop.run(...)` for a top-level synchronous entry point.                                                                                                             |
| A bot cannot resolve a numeric ID                    | A positive ID can name more than one peer kind.                                                              | Pass `message.peer` or a [typed private user](./peers.md) for an authorized conversation.                                                                                                                            |
| A phone challenge needs email                        | Telegram selected setup or email delivery.                                                                   | Use [begin_phone_login](../start/authentication.md#handle-the-challenge-one-step-at-a-time) and follow its current stage.                                                                                            |
| A quick acknowledgement raises `ValueError`          | Full TCP or HTTP does not support quick ACKs.                                                                | Omit both receipt arguments or choose [a compatible mode](./proxies-and-datacenters.md).                                                                                                                             |
| A web transport cannot import its parser             | The standard installation omits the optional web dependencies.                                               | Install `miniproto[web]` into the same environment as the application.                                                                                                                                               |
| A file reference expires repeatedly                  | The source is missing, protected, edited or no longer accessible.                                            | Reacquire the exact attachment through an authorized source. Check [renewal coverage](./media.md#renew-an-expired-reference).                                                                                        |
| The scheduler rejects a part                         | The rounded wire range exceeds a configured byte budget.                                                     | Allow room for alignment, adapted part sizes and CDN verification. Check both the per-DC and shared caps.                                                                                                            |
| Native backend is unavailable                        | The compiled extension did not load or did not expose its baseline symbols.                                  | Check `native_available()`, then use the fallback-aware diagnosis path in [native extension diagnosis](./native-extension.md).                                                                                       |
| A live test or benchmark refuses to run              | The required explicit environment gate or credentials are absent.                                            | Keep it absent for normal local checks. Read [development notes](../project/development.md) and run credentialed workflows only in an isolated authorized environment.                                               |

## Offline checks first

The project commands below exercise source, formatting and type checks without intentionally contacting Telegram:

```pwsh
uv run pytest
uv run ruff format --check .
uv run ruff check .
uv run ty check
```

They are not substitutes for credentialed integration validation. Conversely, the integration and live benchmark commands documented in [development notes](../project/development.md) require explicit opt-in variables and real credentials, may create account-visible activity and must never be run just to diagnose a local import or formatting problem.

When a failure remains ambiguous, reduce it to a fake/local test or a single offline command before changing retries, queue policies, session replacement flags or datacenter configuration. Those controls alter recovery behavior and can obscure the original failure.

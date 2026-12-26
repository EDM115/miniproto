# Production operation

Source: https://edm115.github.io/miniproto/guides/production-operation/

Assign one application component to manage each `Client` instance. The client owns its connection, update machinery, media pools and schedulers, auxiliary download clients and session storage. Use an async context manager to connect and disconnect it:

```python
from miniproto import Client, ClientConfig


async def serve(config: ClientConfig) -> None:
    async with Client(config) as client:
        await run_application_work(client)
```

`connect()` is serialized with `disconnect()` and is repeat-safe while the client remains usable. If update startup fails, connection startup rolls back its state and closes the sender it created. `disconnect()` stops updates and receive dispatch, flushes salt state, releases transport and media resources, closes schedulers and auxiliary download clients, then closes session storage. It continues cleanup after an individual cleanup failure and re-raises the first failure it captured.

`disconnect()` closes session storage, so that client cannot reconnect. Construct a new client after shutdown, including during supervisor retries.

## Shutdown sequence

1. Stop accepting application work that would start new RPCs or transfers.
2. Cancel application-owned tasks consuming `client.iter_updates()`; the iterator is not closed by update-manager shutdown.
3. Exit the client context manager or await `client.disconnect()` from the component that owns it.
4. Let cancellation propagate to the service supervisor after cleanup. Do not replace cancellation with a broad exception handler that leaves the client alive.

The update drainer itself is cancellable, so a shutdown can interrupt raw update processing. Durable update cursor state may already be ahead of a side effect exposed to your application; use idempotent processing and follow the [updates guide](https://edm115.github.io/miniproto/guides/updates.md) for the recovery model.

## Set bounds from workload evidence

The defaults are intentionally finite in a few high-impact places:

- update queues hold 1,000 entries by default and drop the oldest entry on overflow (see [Updates](https://edm115.github.io/miniproto/guides/updates.md) for alternative policies),
- the primary request timeout is 30 seconds, with two retry attempts by default;
- the default transport connects in 10 seconds, reads and writes in 30 seconds and backs off reconnects from 0.25 seconds to at most 5 seconds;
- maximum transport payload size is 16 MiB;
- media download and upload byte budgets default to 16 MiB and 8 MiB and an idle media connection closes after 120 seconds.

These values are limits and retry controls, not service-level guarantees. Derive production queue capacity, concurrency, timeouts and budget settings from observed update rate, handler time, message sizes and an explicit failure budget. The [media guide](https://edm115.github.io/miniproto/guides/media.md) owns transfer API and scheduling details; the [benchmark guide](https://edm115.github.io/miniproto/guides/performance-and-benchmarks.md) explains how to compare changes without mistaking a local result for a general capacity claim.

## Credentials and diagnostic data

The default session storage path is `miniproto.session.sqlite`; durable storage needs an encryption key configured at client construction. The full key-source, rotation, export and test-storage model is documented in [session storage and credential handling](https://edm115.github.io/miniproto/guides/session-security.md).

Logging fields and recognized metric attributes pass through miniproto's redaction helpers for sensitive keys, including session/auth-key material, API hash, bot token, password, proxy credentials and proxy URL. That is a safety net for predictable fields, not a license to emit arbitrary credentials. In particular, redacting text only recognizes key/value-like assignments and cannot infer that an arbitrary message, exception, URL fragment or serialized object contains a secret. Keep secrets out of diagnostic values at the call site.

Use credentialed integration tests and live benchmarks only in a deliberately isolated environment. They require explicit environment gates and real Telegram credentials; do not run them as a routine local test command or against an account whose state cannot be changed. [Development notes](https://edm115.github.io/miniproto/project/development.md) list the current gated commands and variables.

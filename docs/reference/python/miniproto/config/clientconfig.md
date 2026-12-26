---
title: "miniproto.config.ClientConfig"
description: "Immutable client configuration for authentication, session storage, RPCs, updates and media."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.config.ClientConfig"
source_path: "src/miniproto/config.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/config.py#L132"
aliases: ["miniproto.ClientConfig"]
module: "miniproto.config"
---

## `miniproto.config.ClientConfig`

```python
ClientConfig(api_id: int, api_hash: str, session_storage: SessionStorage | None = None, session_path: str | os.PathLike[str] = 'miniproto.session.sqlite', transport: TransportConfig = TransportConfig(), device: DeviceInfo = DeviceInfo(), update_queue_size: int = 1000, update_queue_overflow: UpdateQueueOverflowPolicy = 'drop_oldest', update_duplicate_window: int = 2048, dc_id: int = 2, test_mode: bool = False, request_timeout: float = 30.0, max_request_retries: int = 2, max_reconnect_attempts: int | None = None, max_pending_rpcs: int = 512, flood_sleep_threshold: int | None = None, method_flood_cache_size: int = 512, media_concurrency: int | None = None, media_max_buffer_size: int | None = None, media_download_max_in_flight_bytes_per_dc: int = 16 * 1024 * 1024, media_upload_max_in_flight_bytes_per_dc: int = 8 * 1024 * 1024, media_download_small_queue_limit: int | None = None, media_download_large_queue_limit: int | None = None, media_idle_close: float | None = 120.0, bot_token: str | None = None, media_crypto_workers: int | None = None, auto_refresh_dc_options: bool | None = None, perfect_forward_secrecy: bool = False, temporary_key_lifetime: int = 86400, media_budget: MediaBudget | None = None) -> None
```

Immutable client configuration for authentication, session storage, RPCs, updates and media.

**Parameters:**

- **api_id** (<code>int</code>) – Positive Telegram application identifier.
- **api_hash** (<code>str</code>) – Telegram application secret, excluded from representations.
- **session_storage** (<code>[SessionStorage](/reference/python/miniproto/session/storage/sessionstorage/) | None</code>) – Optional session backend. When omitted, client construction requires `MINIPROTO_SESSION_KEY` and uses encrypted SQLite storage at `session_path`.
- **session_path** (<code>str | PathLike[str]</code>) – Path for the default encrypted SQLite session, defaulting to `"miniproto.session.sqlite"`.
- **transport** (<code>[TransportConfig](/reference/python/miniproto/config/transportconfig/)</code>) – TCP transport configuration.
- **device** (<code>[DeviceInfo](/reference/python/miniproto/config/deviceinfo/)</code>) – Telegram-facing device metadata.
- **update_queue_size** (<code>int</code>) – Capacity of each independent raw and public update queue, defaulting to 1000.
- **update_queue_overflow** (<code>[UpdateQueueOverflowPolicy](/reference/python/miniproto/config/updatequeueoverflowpolicy/)</code>) – Action when either queue fills: `"drop_oldest"` (default), `"drop_newest"`, `"raise"` or `"wait"`.
- **update_duplicate_window** (<code>int</code>) – Number of recent updates retained for duplicate suppression.
- **dc_id** (<code>int</code>) – Initial Telegram datacenter identifier, defaulting to 2.
- **test_mode** (<code>bool</code>) – Select Telegram's test environment when true.
- **auto_refresh_dc_options** (<code>bool | None</code>) – Automatically refresh server routes at startup, expiry, a configuration update or a route miss. The default manages Telegram bootstrap and imported routes, leaving custom endpoint lists pinned. Set explicitly to override discovery.
- **perfect_forward_secrecy** (<code>bool</code>) – Bind a separate RAM-only temporary key on every non-CDN session. Telegram's parallel main session setting also enables this automatically.
- **temporary_key_lifetime** (<code>int</code>) – Requested lifetime in seconds for each bound key, defaulting to one day.
- **request_timeout** (<code>float</code>) – Default per-request timeout in seconds.
- **max_request_retries** (<code>int</code>) – Retry budget shared by transient failures, raw file-reference renewal and automatic flood-wait sleeps. Datacenter migration has a separate limit of at least one retry.
- **max_reconnect_attempts** (<code>int | None</code>) – Optional cap for transport reconnections.
- **max_pending_rpcs** (<code>int</code>) – Maximum concurrently pending RPCs per sender. An additional request immediately raises PendingRpcLimitExceeded.
- **flood_sleep_threshold** (<code>int | None</code>) – Maximum flood-wait duration in seconds to sleep automatically. `None` disables sleeping, `0` surfaces positive waits without sleeping.
- **method_flood_cache_size** (<code>int</code>) – Number of method flood-wait entries to remember.
- **media_concurrency** (<code>int | None</code>) – Optional default concurrent media requests.
- **media_crypto_workers** (<code>int | None</code>) – Maximum large media envelope operations submitted concurrently to the event loop's executor. By default use up to four workers for multi-lane native transfers on multicore hosts. Zero keeps the codec inline.
- **media_budget** (<code>[MediaBudget](/reference/python/miniproto/media/scheduler/mediabudget/) | None</code>) – Optional shared in-flight media budget across clients, DCs, directions and auxiliary sessions on one event loop. This complements per-DC caps and excludes result buffers, caches and disk I/O.
- **media_max_buffer_size** (<code>int | None</code>) – Optional media buffering cap in bytes.
- **media_download_max_in_flight_bytes_per_dc** (<code>int</code>) – Per-DC download scheduler byte budget.
- **media_upload_max_in_flight_bytes_per_dc** (<code>int</code>) – Per-DC upload scheduler byte budget.
- **media_download_small_queue_limit** (<code>int | None</code>) – Optional small-download queue limit.
- **media_download_large_queue_limit** (<code>int | None</code>) – Optional large-download queue limit.
- **media_idle_close** (<code>float | None</code>) – Seconds before unused media lanes close, `None` keeps them open for the client lifetime.
- **bot_token** (<code>str | None</code>) – Optional bot token, excluded from representations.

**Raises:**

- <code>ValueError</code> – If required identifiers or secrets are empty, limits are invalid or a media scheduler budget is below 64 KiB.

<details class="security" open markdown="1">
<summary>Security</summary>

`api_hash`, `bot_token` and the supplied storage backend are hidden from the dataclass representation, but callers remain responsible for protecting configuration values and session storage.

</details>

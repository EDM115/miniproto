# miniproto.auth.dc.select_dc_option()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/dc/select-dc-option/

## `miniproto.auth.dc.select_dc_option()`

```python
select_dc_option(options: Iterable[DCOption], dc_id: int, *, prefer_ipv6: bool = False, prefer_static: bool = False, allow_media_only: bool = False, require_cdn: bool = False, transport: TransportConfig | None = None) -> DCOption
```

Choose the best endpoint for a data center.

**Parameters:**

- **options** (<code>Iterable[[DCOption](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/dcoption.md)]</code>) – Candidate connection options.
- **dc_id** (<code>int</code>) – Required Telegram data-center identifier.
- **prefer_ipv6** (<code>bool</code>) – Prefer an IPv6 candidate when one is available.
- **prefer_static** (<code>bool</code>) – Favor static DC addresses when connecting through a proxy.
- **allow_media_only** (<code>bool</code>) – Prefer dedicated media endpoints, falling back to regular ones.
- **require_cdn** (<code>bool</code>) – Restrict candidates to endpoints explicitly marked as CDN servers.
- **transport** (<code>[TransportConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md) | None</code>) – Optional connection policy for obfuscated-only endpoints, proxy addresses and web port restrictions.

**Returns:**

- <code>[DCOption](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/dcoption.md)</code> – The best eligible endpoint, prioritizing the requested role before IP family.

**Raises:**

- <code>ValueError</code> – If no endpoint matches `dc_id` and the optional CDN requirement.

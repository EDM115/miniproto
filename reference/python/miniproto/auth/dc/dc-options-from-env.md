# miniproto.auth.dc.dc_options_from_env()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/dc/dc-options-from-env/

## `miniproto.auth.dc.dc_options_from_env()`

```python
dc_options_from_env(environ: Mapping[str, str] | None = None) -> tuple[DCOption, ...]
```

Read local test-DC overrides from environment-style mappings.

**Parameters:**

- **environ** (<code>Mapping[str, str] | None</code>) – Mapping to read instead of :data:`os.environ`, defaulting to the process environment.

**Returns:**

- <code>tuple[[DCOption](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/dcoption.md), ...]</code> – Static options for populated `MINIPROTO_TEST_DC1` through `MINIPROTO_TEST_DC5` entries.

**Raises:**

- <code>ValueError</code> – If an override is not a valid `host:port` or `[ipv6]:port` endpoint.

# miniproto.errors.DatacenterMigration

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/datacentermigration/

## `miniproto.errors.DatacenterMigration`

```python
DatacenterMigration(dc_id: int, *, kind: str = 'MIGRATE', message: str | None = None, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[InvalidDatacenter](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invaliddatacenter.md)</code>

Telegram directs the request to `dc_id` for a named migration kind.

Create a migration error from the target DC and migration kind.

**Parameters:**

- **dc_id** (<code>int</code>) – Target Telegram data-center ID.
- **kind** (<code>str</code>) – Migration family extracted from Telegram's symbolic error name.
- **message** (<code>str | None</code>) – Optional raw error text; a migration name is generated when absent.
- **request** (<code>object | None</code>) – Optional request that Telegram directed to another DC.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.

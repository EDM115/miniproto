# miniproto.types.Update

Source: https://edm115.github.io/miniproto/reference/python/miniproto/types/update/

## `miniproto.types.Update`

```python
Update(date: datetime = _utc_now(), raw: object | None = None) -> None
```

Base normalized update with a UTC creation timestamp and optional raw payload.

**Attributes:**

- **date** (<code>datetime</code>) – Time associated with the update, generated as current UTC time when omitted.
- **raw** (<code>object | None</code>) – Optional original Telegram TL object retained for low-level inspection.

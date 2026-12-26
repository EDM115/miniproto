# miniproto.observability.emit_event()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/emit-event/

## `miniproto.observability.emit_event()`

```python
emit_event(logger: logging.Logger, level: int, event: str, **fields: object) -> None
```

Emit one structured miniproto event if the level is enabled.

**Parameters:**

- **logger** (<code>Logger</code>) – Destination logger.
- **level** (<code>int</code>) – Standard-library numeric log level.
- **event** (<code>str</code>) – Stable event name used as the log message and event field.
- `**fields` (<code>object</code>) – Additional fields passed to the redacting formatter.

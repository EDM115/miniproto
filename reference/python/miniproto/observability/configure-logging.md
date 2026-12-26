# miniproto.observability.configure_logging()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/configure-logging/

## `miniproto.observability.configure_logging()`

```python
configure_logging(level: str | int = 'INFO', *, format: LogFormat = 'text', stream: TextIO | None = None) -> None
```

Install one redacting handler on the miniproto root logger.

**Parameters:**

- **level** (<code>str | int</code>) – Logging level name or numeric level, defaulting to `"INFO"`.
- **format** (<code>[LogFormat](https://edm115.github.io/miniproto/reference/python/miniproto/observability/logformat.md)</code>) – Event format, either `"text"` (default) or `"json"`.
- **stream** (<code>TextIO | None</code>) – Optional handler output stream; defaults to standard error.

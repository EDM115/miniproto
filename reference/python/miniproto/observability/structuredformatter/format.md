# miniproto.observability.StructuredFormatter.format()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/structuredformatter/format/

## `miniproto.observability.StructuredFormatter.format()`

```python
format(record: logging.LogRecord) -> str
```

Format a record while redacting event fields and exception text.

**Parameters:**

- **record** (<code>LogRecord</code>) – Standard-library log record.

**Returns:**

- <code>str</code> – Redacted text or compact JSON according to the configured format.

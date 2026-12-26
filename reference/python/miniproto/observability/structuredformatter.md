# miniproto.observability.StructuredFormatter

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/structuredformatter/

## `miniproto.observability.StructuredFormatter`

```python
StructuredFormatter(*, fmt: LogFormat = 'text') -> None
```

Bases: <code>Formatter</code>

Formatter that redacts structured events and optionally emits compact JSON.

Initialize the formatter.

**Parameters:**

- **fmt** (<code>[LogFormat](https://edm115.github.io/miniproto/reference/python/miniproto/observability/logformat.md)</code>) – `"text"` (default) or compact `"json"` event output.

## Public members

- [`format()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/structuredformatter/format.md) — Format a record while redacting event fields and exception text.

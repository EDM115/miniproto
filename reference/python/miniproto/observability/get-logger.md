# miniproto.observability.get_logger()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/get-logger/

## `miniproto.observability.get_logger()`

```python
get_logger(name: str | None = None) -> logging.Logger
```

Return the root miniproto logger or a named child logger.

**Parameters:**

- **name** (<code>str | None</code>) – Optional child-name suffix.

**Returns:**

- <code>Logger</code> – The requested standard-library logger.

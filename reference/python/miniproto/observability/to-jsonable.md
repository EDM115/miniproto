# miniproto.observability.to_jsonable()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/observability/to-jsonable/

## `miniproto.observability.to_jsonable()`

```python
to_jsonable(value: object) -> object
```

Recursively convert supported observability values into JSON-compatible shapes.

**Parameters:**

- **value** (<code>object</code>) – Snapshot, event, mapping, list, tuple or leaf value.

**Returns:**

- <code>object</code> – `ResourceSnapshot`, `MemoryDelta` and `MetricEvent` as dictionaries, mappings with string keys, lists/tuples as lists or other values unchanged. Unsupported leaves can still prevent JSON encoding.

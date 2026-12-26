# miniproto.connection.obfuscation.mtproxy_address()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/obfuscation/mtproxy-address/

## `miniproto.connection.obfuscation.mtproxy_address()`

```python
mtproxy_address(url: str) -> tuple[ConnectionEndpoint, bytes]
```

Validate an explicit MTProxy URL without including its secret in diagnostics

**Parameters:**

- **url** (<code>str</code>) – Proxy location in `mtproxy://host:port?secret=HEX` form.

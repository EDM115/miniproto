# miniproto.mtproto.state.MTProtoState.apply_server_salt()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/apply-server-salt/

## `miniproto.mtproto.state.MTProtoState.apply_server_salt()`

```python
apply_server_salt(server_salt: int) -> None
```

Replace the current server salt after masking it to 64 bits.

**Parameters:**

- **server_salt** (<code>int</code>) – New server-supplied salt.

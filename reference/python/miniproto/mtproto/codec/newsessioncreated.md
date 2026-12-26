# miniproto.mtproto.codec.NewSessionCreated

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/newsessioncreated/

## `miniproto.mtproto.codec.NewSessionCreated`

```python
NewSessionCreated(first_msg_id: int, unique_id: int, server_salt: int) -> None
```

MTProto notification that establishes a new server session and salt.

**Attributes:**

- **first_msg_id** (<code>int</code>) – First client message ID in the session.
- **unique_id** (<code>int</code>) – Server-provided session uniqueness value.
- **server_salt** (<code>int</code>) – Initial 64-bit server salt.

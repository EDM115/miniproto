# miniproto.mtproto.codec.DestroyAuthKeyResult

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/destroyauthkeyresult/

## `miniproto.mtproto.codec.DestroyAuthKeyResult`

```python
DestroyAuthKeyResult(status: Literal['ok', 'none', 'fail']) -> None
```

Server result for `destroy_auth_key`.

**Attributes:**

- **status** (<code>Literal['ok', 'none', 'fail']</code>) – Whether the key was destroyed, absent or could not be destroyed.

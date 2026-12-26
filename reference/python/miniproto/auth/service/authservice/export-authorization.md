# miniproto.auth.service.AuthService.export_authorization()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/export-authorization/

## `miniproto.auth.service.AuthService.export_authorization()`

```python
export_authorization(dc_id: int) -> types.AuthExportedAuthorization
```

Export the current user authorization for import at another data center.

**Parameters:**

- **dc_id** (<code>int</code>) – Target data-center identifier.

**Returns:**

- <code>AuthExportedAuthorization</code> – Telegram's short-lived exported authorization payload.

**Raises:**

- <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code> – If Telegram returns an unexpected export response.

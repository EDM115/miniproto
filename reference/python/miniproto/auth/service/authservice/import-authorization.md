# miniproto.auth.service.AuthService.import_authorization()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/import-authorization/

## `miniproto.auth.service.AuthService.import_authorization()`

```python
import_authorization(exported: types.AuthExportedAuthorization) -> object
```

Import an exported authorization and persist it when it includes user data.

**Parameters:**

- **exported** (<code>AuthExportedAuthorization</code>) – Authorization previously exported for this data center.

**Returns:**

- <code>object</code> – Telegram's import result, which may or may not include an authorization object.

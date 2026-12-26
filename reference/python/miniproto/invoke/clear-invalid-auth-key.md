# miniproto.invoke.clear_invalid_auth_key()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/clear-invalid-auth-key/

## `miniproto.invoke.clear_invalid_auth_key()`

```python
clear_invalid_auth_key(storage: SessionStorage, config: ClientConfig, *, expected_auth_key: AuthKey | None = None, forget_login: bool = False, future_token: bytes | None = None) -> bool
```

Atomically clear rejected origin credentials, preserving replacements and unrelated DCs.

**Parameters:**

- **storage** (<code>[SessionStorage](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage.md)</code>) – Session storage to mutate.
- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Supplies the fallback DC when parsing a legacy session mapping.
- **expected_auth_key** (<code>[AuthKey](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/authkey.md) | None</code>) – Rejected key and owning DC to compare atomically. Omission explicitly clears the current primary key and user without comparing provenance.
- **forget_login** (<code>bool</code>) – Clear account-scoped caches too if and only if the active key matches.
- **future_token** (<code>bytes | None</code>) – Optional token returned by the logout operation.

**Returns:**

- <code>bool</code> – Whether the active login was cleared rather than a foreign or already replaced key.

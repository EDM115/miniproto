# miniproto.auth.service.AuthService.handle_dc_migration()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/handle-dc-migration/

## `miniproto.auth.service.AuthService.handle_dc_migration()`

```python
handle_dc_migration(error: DatacenterMigration) -> types.AuthExportedAuthorization | None
```

Prepare Telegram's requested DC migration without changing the active session.

Authenticated sessions export authorization through the source DC. The caller must prepare the target key, import the authorization when present and atomically activate the target DC, key and salt only after preparation succeeds.

**Parameters:**

- **error** (<code>[DatacenterMigration](https://edm115.github.io/miniproto/reference/python/miniproto/errors/datacentermigration.md)</code>) – Classified Telegram migration response with the target `dc_id`.

**Returns:**

- <code>AuthExportedAuthorization | None</code> – An exported authorization for authenticated sessions, otherwise `None`.

**Raises:**

- <code>[InvalidDatacenter](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invaliddatacenter.md)</code> – If Telegram requests the already-selected DC.

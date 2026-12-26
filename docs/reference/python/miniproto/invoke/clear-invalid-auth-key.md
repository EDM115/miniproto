---
title: "miniproto.invoke.clear_invalid_auth_key"
description: "Atomically clear rejected origin credentials, preserving replacements and unrelated DCs."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.invoke.clear_invalid_auth_key"
source_path: "src/miniproto/invoke.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/invoke.py#L694"
module: "miniproto.invoke"
---

## `miniproto.invoke.clear_invalid_auth_key()`

```python
clear_invalid_auth_key(storage: SessionStorage, config: ClientConfig, *, expected_auth_key: AuthKey | None = None, forget_login: bool = False, future_token: bytes | None = None) -> bool
```

Atomically clear rejected origin credentials, preserving replacements and unrelated DCs.

**Parameters:**

- **storage** (<code>[SessionStorage](/reference/python/miniproto/session/storage/sessionstorage/)</code>) – Session storage to mutate.
- **config** (<code>[ClientConfig](/reference/python/miniproto/config/clientconfig/)</code>) – Supplies the fallback DC when parsing a legacy session mapping.
- **expected_auth_key** (<code>[AuthKey](/reference/python/miniproto/session/models/authkey/) | None</code>) – Rejected key and owning DC to compare atomically. Omission explicitly clears the current primary key and user without comparing provenance.
- **forget_login** (<code>bool</code>) – Clear account-scoped caches too if and only if the active key matches.
- **future_token** (<code>bytes | None</code>) – Optional token returned by the logout operation.

**Returns:**

- <code>bool</code> – Whether the active login was cleared rather than a foreign or already replaced key.

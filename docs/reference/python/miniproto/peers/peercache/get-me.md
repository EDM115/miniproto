---
title: "miniproto.peers.PeerCache.get_me"
description: "Return the authenticated user, reading cache unless ``refresh`` is true."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.peers.PeerCache.get_me"
source_path: "src/miniproto/peers.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/peers.py#L177"
module: "miniproto.peers"
---

## `miniproto.peers.PeerCache.get_me()`

```python
get_me(*, refresh: bool = False, require_auth_key: bool = False) -> User
```

Return the authenticated user, reading cache unless `refresh` is true.

**Parameters:**

- **refresh** (<code>bool</code>) – When true, try `users.getUsers(inputUserSelf)` first. If the result contains no concrete user, return a cached identity when one exists, otherwise raise `Unauthorized`.
- **require_auth_key** (<code>bool</code>) – Require a session authorization key before reading an identity or contacting Telegram.

**Raises:**

- <code>[Unauthorized](/reference/python/miniproto/errors/unauthorized/)</code> – If a required authorization key is absent or neither Telegram nor the cache provides a concrete user.

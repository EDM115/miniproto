# miniproto.client.Client.get_me()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/get-me/

## `miniproto.client.Client.get_me()`

```python
get_me(*, refresh: bool = False) -> User
```

Return the authorized user, optionally bypassing the peer cache.

**Parameters:**

- **refresh** (<code>bool</code>) – Attempt a Telegram fetch before reading cached identity. If the response contains no concrete user, the peer cache can still return its stored identity.

**Raises:**

- <code>[Unauthorized](https://edm115.github.io/miniproto/reference/python/miniproto/errors/unauthorized.md)</code> – If no authorized session is available.

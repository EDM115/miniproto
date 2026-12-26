# miniproto.media.references.FileReferenceCache

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/

## `miniproto.media.references.FileReferenceCache`

```python
FileReferenceCache(*, capacity: int = 1024) -> None
```

Remember a bounded set of file origins within a single client login.

Create an empty registry, allocating storage only after a relevant observation.

**Parameters:**

- **capacity** (<code>int</code>) – Maximum distinct file identities retained in memory.

## Public members

- [`clear()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/clear.md) — Discard all login-bound state and invalidate outstanding refresh callbacks.
- [`observe_chats()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/observe-chats.md) — Apply group and channel restrictions before indexing associated messages.
- [`is_protected()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/is-protected.md) — Check retained media flags and known conversation restrictions.
- [`observe()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/observe.md) — Index a successful plain RPC result from the current login.
- [`observe_short_sent()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/observe-short-sent.md) — Recover the origin of a committed short send without keeping the original request.
- [`observe_update()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/observe-update.md) — Index one raw update after the update manager has ordered and committed it.
- [`explicit_refresher()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/explicit-refresher.md) — Prepare a single explicit Telegram lookup without registering a reusable file origin.
- [`refresher()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/refresher.md) — Bind the download's retained source and login to a one-shot renewal callback.
- [`renew_location()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/renew-location.md) — Renew one rejected input without recursively retrying the lookup that owns its lock.
- [`refresh_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencecache/refresh-media.md) — Renew a single unambiguous reusable send, returning the identical object on a miss.

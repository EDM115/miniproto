---
title: "miniproto.media.references.FileReferenceCache"
description: "Remember a bounded set of file origins within a single client login."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.media.references.FileReferenceCache"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L231"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache`

```python
FileReferenceCache(*, capacity: int = 1024) -> None
```

Remember a bounded set of file origins within a single client login.

Create an empty registry, allocating storage only after a relevant observation.

**Parameters:**

- **capacity** (<code>int</code>) – Maximum distinct file identities retained in memory.

## Public members

- [`clear()`](/reference/python/miniproto/media/references/filereferencecache/clear/) — Discard all login-bound state and invalidate outstanding refresh callbacks.
- [`observe_chats()`](/reference/python/miniproto/media/references/filereferencecache/observe-chats/) — Apply group and channel restrictions before indexing associated messages.
- [`is_protected()`](/reference/python/miniproto/media/references/filereferencecache/is-protected/) — Check retained media flags and known conversation restrictions.
- [`observe()`](/reference/python/miniproto/media/references/filereferencecache/observe/) — Index a successful plain RPC result from the current login.
- [`observe_short_sent()`](/reference/python/miniproto/media/references/filereferencecache/observe-short-sent/) — Recover the origin of a committed short send without keeping the original request.
- [`observe_update()`](/reference/python/miniproto/media/references/filereferencecache/observe-update/) — Index one raw update after the update manager has ordered and committed it.
- [`explicit_refresher()`](/reference/python/miniproto/media/references/filereferencecache/explicit-refresher/) — Prepare a single explicit Telegram lookup without registering a reusable file origin.
- [`refresher()`](/reference/python/miniproto/media/references/filereferencecache/refresher/) — Bind the download's retained source and login to a one-shot renewal callback.
- [`renew_location()`](/reference/python/miniproto/media/references/filereferencecache/renew-location/) — Renew one rejected input without recursively retrying the lookup that owns its lock.
- [`refresh_media()`](/reference/python/miniproto/media/references/filereferencecache/refresh-media/) — Renew a single unambiguous reusable send, returning the identical object on a miss.

---
title: "miniproto.media.download.DownloadRangeCache"
description: "Async LRU cache that shares exact media-range fetches and limits background prefetch tasks."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.media.download.DownloadRangeCache"
source_path: "src/miniproto/media/download.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/download.py#L206"
aliases: ["miniproto.media.DownloadRangeCache"]
module: "miniproto.media.download"
---

## `miniproto.media.download.DownloadRangeCache`

```python
DownloadRangeCache(*, max_bytes: int = DEFAULT_RANGE_CACHE_BYTES, max_entries: int = 4096) -> None
```

Async LRU cache that shares exact media-range fetches and limits background prefetch tasks.

**Parameters:**

- **max_bytes** (<code>int</code>) – Maximum completed payload bytes retained by the LRU, defaults to :data:`DEFAULT_RANGE_CACHE_BYTES`. Pending fetches have a separate lifetime and do not count against this capacity.
- **max_entries** (<code>int</code>) – Maximum completed ranges retained by the LRU, defaults to 4096, independently limiting entry metadata.

<details class="resource-semantics" open markdown="1">
<summary>Resource Semantics</summary>

Entries use `(SHA-256(key), offset, limit)`, keeping identity metadata fixed at 32 bytes per key. Pending fetches use the same bounded identities, their count follows caller concurrency. Cancelling a waiter leaves the shared fetch running. Downloads borrow this cache and do not clear it when they finish or close. Keep the fetch's invoker available until its work finishes or `clear()` cancels and joins it. Cached payloads are not zeroized.

</details>

Initialize an empty bounded cache.

**Parameters:**

- **max_bytes** (<code>int</code>) – Positive aggregate byte capacity for cached payloads.
- **max_entries** (<code>int</code>) – Positive count limit for completed ranges, independent of payload capacity.

**Raises:**

- <code>ValueError</code> – `max_bytes` or `max_entries` is not positive.

## Public members

- [`get()`](/reference/python/miniproto/media/download/downloadrangecache/get/) — Return and refresh an exact cached range or `None` on a cache miss.
- [`put()`](/reference/python/miniproto/media/download/downloadrangecache/put/) — Store a non-empty fitting range and evict least-recently-used entries.
- [`get_or_fetch()`](/reference/python/miniproto/media/download/downloadrangecache/get-or-fetch/) — Return a cached range or await one task shared by concurrent callers.
- [`prefetch()`](/reference/python/miniproto/media/download/downloadrangecache/prefetch/) — Schedule a best-effort cached fetch, skipping it when 32 background tasks are active.
- [`clear()`](/reference/python/miniproto/media/download/downloadrangecache/clear/) — Evict all values and cancel deduplicated or background cache tasks.

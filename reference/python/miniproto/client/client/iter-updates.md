# miniproto.client.Client.iter_updates()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/iter-updates/

## `miniproto.client.Client.iter_updates()`

```python
iter_updates() -> AsyncGenerator[Update]
```

Yield updates accepted by the update manager's public FIFO queue.

Multiple iterators compete for items from the same queue. Raw processing persists cursor and duplicate state before delivery. Gap-recovered events may precede the live update that triggered recovery.

An iterator becomes active on its first `anext` and stays active until closed or cancelled. With handlers registered, only active iterators retain new queue entries, callback-only events are not available retroactively. Without handlers, the bounded queue also retains updates before iteration starts.

**Yields:**

- <code>AsyncGenerator[[Update](https://edm115.github.io/miniproto/reference/python/miniproto/types/update.md)]</code> – Public `Update` instances, subject to configured overflow and duplicate suppression.

<details class="lifecycle" open markdown="1">
<summary>Lifecycle</summary>

`disconnect` does not end or wake this iterator. Cancel a waiting consumer or close the iterator when finished.

</details>

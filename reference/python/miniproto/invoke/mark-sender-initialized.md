# miniproto.invoke.mark_sender_initialized()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/mark-sender-initialized/

## `miniproto.invoke.mark_sender_initialized()`

```python
mark_sender_initialized(sender: object) -> None
```

Mark a sender as initialized when it permits dynamic state attributes.

Slot-only test doubles intentionally keep the default always-wrap behavior.

**Parameters:**

- **sender** (<code>object</code>) – Sender or compatible object to mark when it accepts dynamic attributes.

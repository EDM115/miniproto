# miniproto.mtproto.codec.HttpWait

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/httpwait/

## `miniproto.mtproto.codec.HttpWait`

```python
HttpWait(max_delay: int, wait_after: int, max_wait: int) -> None
```

HTTP-only long-poll parameters, in milliseconds.

**Attributes:**

- **max_delay** (<code>int</code>) – Maximum delay after the first queued message.
- **wait_after** (<code>int</code>) – Delay after the latest queued message.
- **max_wait** (<code>int</code>) – Maximum delay even when no messages arrive.

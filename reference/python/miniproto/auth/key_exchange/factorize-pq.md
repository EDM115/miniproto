# miniproto.auth.key_exchange.factorize_pq()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/factorize-pq/

## `miniproto.auth.key_exchange.factorize_pq()`

```python
factorize_pq(pq: int) -> tuple[int, int]
```

Factor Telegram's small composite `pq` and return its factors in ascending order.

**Parameters:**

- **pq** (<code>int</code>) – Positive composite challenge decoded from Telegram's `resPQ` response.

**Raises:**

- <code>ValueError</code> – If the selected factorizer rejects `pq` or returns invalid factors.

# miniproto.crypto.native.pq_factorize()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/pq-factorize/

## `miniproto.crypto.native.pq_factorize()`

```python
pq_factorize(pq: int) -> tuple[int, int]
```

Factor the composite integer used by the MTProto handshake.

**Parameters:**

- **pq** (<code>int</code>) – A composite integer in the inclusive range four through `2**64 - 1`.

**Returns:**

- <code>tuple[int, int]</code> – The two factors in ascending order.

**Raises:**

- <code>ValueError</code> – If `pq` is outside the supported range, prime or exceeds the factorization work budget.

Both backends limit Pollard-rho to sixteen attempts of at most 100,000 iterations each. This synchronous protocol helper has a finite work budget, not a fixed latency guarantee.

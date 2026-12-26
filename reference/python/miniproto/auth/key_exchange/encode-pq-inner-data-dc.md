# miniproto.auth.key_exchange.encode_pq_inner_data_dc()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/encode-pq-inner-data-dc/

## `miniproto.auth.key_exchange.encode_pq_inner_data_dc()`

```python
encode_pq_inner_data_dc(inner: PQInnerDataDC) -> bytes
```

Serialize `p_q_inner_data_dc` or `p_q_inner_data_temp_dc` before applying Telegram RSA padding.

**Parameters:**

- **inner** (<code>[PQInnerDataDC](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/pqinnerdatadc.md)</code>) – Exchange-specific factors, nonces and target DC payload.

**Returns:**

- <code>bytes</code> – Constructor-prefixed Telegram TL bytes.

# miniproto.auth.key_exchange.encode_client_dh_inner_data()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/encode-client-dh-inner-data/

## `miniproto.auth.key_exchange.encode_client_dh_inner_data()`

```python
encode_client_dh_inner_data(inner: ClientDHInnerData) -> bytes
```

Serialize `client_DH_inner_data` before temporary AES-IGE encryption.

**Parameters:**

- **inner** (<code>[ClientDHInnerData](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/clientdhinnerdata.md)</code>) – Client DH nonces, retry identifier and public value to encode.

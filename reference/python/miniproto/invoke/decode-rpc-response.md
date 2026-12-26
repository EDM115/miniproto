# miniproto.invoke.decode_rpc_response()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/decode-rpc-response/

## `miniproto.invoke.decode_rpc_response()`

```python
decode_rpc_response(raw_result: object, raw_request: object, *, max_output_size: int = DEFAULT_GZIP_MAX_OUTPUT_SIZE) -> object
```

Decode and validate an RPC result, translating Telegram error bodies.

**Parameters:**

- **raw_result** (<code>object</code>) – Sender result, possibly encoded bytes or an MTProto error object.
- **raw_request** (<code>object</code>) – Original request used to infer and validate its result type.
- **max_output_size** (<code>int</code>) – Maximum decompressed bytes per gzip wrapper, defaulting to 16 MiB.

**Returns:**

- <code>object</code> – The decoded result matching the request's declared TL result type.

**Raises:**

- <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code> – A classified Telegram RPC error when the result is an error body.
- <code>[ResultTypeMismatch](https://edm115.github.io/miniproto/reference/python/miniproto/errors/resulttypemismatch.md)</code> – If a non-generic decoded result disagrees with the request contract.
- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If an encoded result is malformed or contains trailing bytes.
- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If gzip expansion, nesting or stream validity violates the decoding bounds.

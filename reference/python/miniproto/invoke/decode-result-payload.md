# miniproto.invoke.decode_result_payload()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/decode-result-payload/

## `miniproto.invoke.decode_result_payload()`

```python
decode_result_payload(raw_result: object, expected_type: str | None = None, *, max_output_size: int = DEFAULT_GZIP_MAX_OUTPUT_SIZE) -> object
```

Decode RPC result bytes through at most 16 gzip wrappers, preserving decoded values.

**Parameters:**

- **raw_result** (<code>object</code>) – Encoded or already decoded sender result.
- **expected_type** (<code>str | None</code>) – Optional TL result type used to decode primitive result payloads.
- **max_output_size** (<code>int</code>) – Maximum decompressed bytes per gzip wrapper, defaulting to 16 MiB.

**Returns:**

- <code>object</code> – The recursively unpacked and decoded result object.

**Raises:**

- <code>[TLCodecError](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md)</code> – If the payload cannot be decoded exactly.
- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If gzip expansion, nesting or stream validity violates the decoding bounds.

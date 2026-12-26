# miniproto.tl

Source: https://edm115.github.io/miniproto/reference/python/miniproto/tl/

## `miniproto.tl`

Public TL primitive and object codec APIs.

## Types and constants

- [`BOOL_FALSE_ID`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/bool-false-id.md) — Public attribute `miniproto.tl.codec.BOOL_FALSE_ID`.
- [`BOOL_TRUE_ID`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/bool-true-id.md) — Public attribute `miniproto.tl.codec.BOOL_TRUE_ID`.
- [`VECTOR_CONSTRUCTOR_ID`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/vector-constructor-id.md) — Public attribute `miniproto.tl.codec.VECTOR_CONSTRUCTOR_ID`.

## Classes

- [`TLCodecError`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/tlcodecerror.md) — Raised when TL wire data, types or generated metadata cannot be encoded or decoded.
- [`UnknownConstructorError`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/unknownconstructorerror.md) — The wire constructor is absent from the pinned layer and built-in TL types.

## Functions

- [`decode_bool()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-bool.md) — Decode a TL `Bool` constructor.
- [`decode_bytes()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-bytes.md) — Decode a TL length-prefixed byte string.
- [`decode_constructor_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-constructor-id.md) — Decode an unsigned TL constructor identifier.
- [`decode_double()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-double.md) — Decode a TL `double`.
- [`decode_int()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-int.md) — Decode a signed TL `int`.
- [`decode_int128()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-int128.md) — Decode an unsigned 128-bit TL integer.
- [`decode_int256()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-int256.md) — Decode an unsigned 256-bit TL integer.
- [`decode_long()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-long.md) — Decode a signed TL `long`.
- [`decode_object()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-object.md) — Decode a primitive or generated TL object selected by its constructor.
- [`decode_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-string.md) — Decode a UTF-8 TL string.
- [`decode_uint()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-uint.md) — Decode an unsigned 32-bit TL value.
- [`decode_vector()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/decode-vector.md) — Decode a TL vector whose elements consume wire bytes.
- [`deserialize_object()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/deserialize-object.md) — Deserialize one generated TL object of an expected class.
- [`encode_bool()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-bool.md) — Encode a TL `Bool` constructor.
- [`encode_bytes()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-bytes.md) — Encode TL's length-prefixed, padded byte-string value.
- [`encode_constructor_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-constructor-id.md) — Encode a TL constructor identifier as an unsigned 32-bit value.
- [`encode_double()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-double.md) — Encode a TL `double`.
- [`encode_int()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-int.md) — Encode a signed TL `int`.
- [`encode_int128()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-int128.md) — Encode an unsigned 128-bit TL integer.
- [`encode_int256()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-int256.md) — Encode an unsigned 256-bit TL integer.
- [`encode_long()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-long.md) — Encode a signed TL `long`.
- [`encode_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-string.md) — UTF-8 encode a string as a TL byte string.
- [`encode_uint()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-uint.md) — Encode an unsigned 32-bit TL value.
- [`encode_vector()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/encode-vector.md) — Encode a TL vector whose elements consume wire bytes.
- [`serialize_object()`](https://edm115.github.io/miniproto/reference/python/miniproto/tl/codec/serialize-object.md) — Serialize a generated TL object using its generated or generic metadata path.

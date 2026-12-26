# miniproto.connection.framing.create_frame_codec()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/create-frame-codec/

## `miniproto.connection.framing.create_frame_codec()`

```python
create_frame_codec(mode: TransportMode | str, *, max_payload_size: int, server_side: bool = False) -> TransportFrameCodec
```

Select the native TCP framing codec when available, otherwise the Python codec.

**Parameters:**

- **mode** (<code>[TransportMode](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportmode.md) | str</code>) – Requested TCP transport mode.
- **max_payload_size** (<code>int</code>) – Maximum permitted unframed MTProto payload size.
- **server_side** (<code>bool</code>) – Whether decoding models traffic received by a server.

**Returns:**

- <code>[TransportFrameCodec](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transportframecodec.md)</code> – The native adapter when its extension is available; otherwise the
- <code>[TransportFrameCodec](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transportframecodec.md)</code> – behavior-equivalent pure-Python incremental codec.

**Raises:**

- <code>ValueError</code> – If the selected codec rejects the mode or payload bound.
- <code>OverflowError</code> – If a native payload bound cannot fit the platform's unsigned size type.
- <code>RuntimeError</code> – If the native extension is found but cannot initialize.

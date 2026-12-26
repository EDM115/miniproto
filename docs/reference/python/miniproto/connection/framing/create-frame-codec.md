---
title: "miniproto.connection.framing.create_frame_codec"
description: "Select the native TCP framing codec when available, otherwise the Python codec."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.framing.create_frame_codec"
source_path: "src/miniproto/connection/framing.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/framing.py#L583"
module: "miniproto.connection.framing"
---

## `miniproto.connection.framing.create_frame_codec()`

```python
create_frame_codec(mode: TransportMode | str, *, max_payload_size: int, server_side: bool = False) -> TransportFrameCodec
```

Select the native TCP framing codec when available, otherwise the Python codec.

**Parameters:**

- **mode** (<code>[TransportMode](/reference/python/miniproto/config/transportmode/) | str</code>) – Requested TCP transport mode.
- **max_payload_size** (<code>int</code>) – Maximum permitted unframed MTProto payload size.
- **server_side** (<code>bool</code>) – Whether decoding models traffic received by a server.

**Returns:**

- <code>[TransportFrameCodec](/reference/python/miniproto/connection/framing/transportframecodec/)</code> – The native adapter when its extension is available; otherwise the
- <code>[TransportFrameCodec](/reference/python/miniproto/connection/framing/transportframecodec/)</code> – behavior-equivalent pure-Python incremental codec.

**Raises:**

- <code>ValueError</code> – If the selected codec rejects the mode or payload bound.
- <code>OverflowError</code> – If a native payload bound cannot fit the platform's unsigned size type.
- <code>RuntimeError</code> – If the native extension is found but cannot initialize.

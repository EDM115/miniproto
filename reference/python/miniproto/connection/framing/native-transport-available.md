# miniproto.connection.framing.native_transport_available()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/native-transport-available/

## `miniproto.connection.framing.native_transport_available()`

```python
native_transport_available() -> bool
```

Return whether the imported native module exposes `TransportCodec`.

Merely importing `miniproto._native` is insufficient: this is true only
when that import succeeds and provides the codec capability required here.

# miniproto.mtproto.state.MTProtoState.next_seq_no()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/state/mtprotostate/next-seq-no/

## `miniproto.mtproto.state.MTProtoState.next_seq_no()`

```python
next_seq_no(*, content_related: bool) -> int
```

Allocate the next MTProto sequence number.

**Parameters:**

- **content_related** (<code>bool</code>) – Whether this message advances the content-related counter.

**Returns:**

- <code>int</code> – Even non-content or odd content-related sequence number.

# miniproto.mtproto.codec.FutureSalt

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/futuresalt/

## `miniproto.mtproto.codec.FutureSalt`

```python
FutureSalt(valid_since: int, valid_until: int, salt: int) -> None
```

A server salt valid during a specific time interval.

**Parameters:**

- **valid_since** (<code>int</code>) – First Unix timestamp at which this salt is valid.
- **valid_until** (<code>int</code>) – End of the validity interval in Unix seconds.
- **salt** (<code>int</code>) – 64-bit server salt.

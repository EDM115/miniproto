# groupCallStreamChannel

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/group-call-stream-channel/

## Signature

```tl
groupCallStreamChannel#80eb48af channel:int scale:int last_timestamp_ms:long = GroupCallStreamChannel;
```

## Result type

`GroupCallStreamChannel`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| channel | int | — | — |  |
| scale | int | — | — |  |
| last_timestamp_ms | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import GroupCallStreamChannel
```

Public access: `miniproto.raw.types.GroupCallStreamChannel`.

## Result family

[`GroupCallStreamChannel`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-stream-channel.md)

## Relationships

- Result family: [`GroupCallStreamChannel`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-stream-channel.md)
- Accepted by: [`phone.groupCallStreamChannels`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call-stream-channels.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

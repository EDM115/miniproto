# groupCallMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/group-call-message/

## Signature

```tl
groupCallMessage#1a8afc7e flags:# from_admin:flags.1?true id:int from_id:Peer date:int message:TextWithEntities paid_message_stars:flags.0?long = GroupCallMessage;
```

## Result type

`GroupCallMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| from_admin | flags.1?true | flags.1 | — |  |
| id | int | — | — |  |
| from_id | Peer | — | — |  |
| date | int | — | — |  |
| message | TextWithEntities | — | — |  |
| paid_message_stars | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| from_admin | 1 | Controlled by `flags`; present when this bit is set. |
| paid_message_stars | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GroupCallMessage
```

Public access: `miniproto.raw.types.GroupCallMessage`.

## Result family

[`GroupCallMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-message.md)

## Relationships

- Result family: [`GroupCallMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-message.md)
- Accepted by: [`updateGroupCallMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-group-call-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

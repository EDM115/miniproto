# messages.messageEditData

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/message-edit-data/

## Signature

```tl
messages.messageEditData#26b5dde6 flags:# caption:flags.0?true = messages.MessageEditData;
```

## Result type

`messages.MessageEditData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| caption | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| caption | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesMessageEditData
```

Public access: `miniproto.raw.types.MessagesMessageEditData`.

## Result family

[`messages.MessageEditData`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-message-edit-data.md)

## Relationships

- Result family: [`messages.MessageEditData`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-message-edit-data.md)
- Returned by: [`messages.getMessageEditData()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-message-edit-data.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# inputBusinessChatLink

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-business-chat-link/

## Signature

```tl
inputBusinessChatLink#11679fa7 flags:# message:string entities:flags.0?Vector<MessageEntity> title:flags.1?string = InputBusinessChatLink;
```

## Result type

`InputBusinessChatLink`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| message | string | — | — |  |
| entities | flags.0?Vector<MessageEntity> | flags.0 | — |  |
| title | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| entities | 0 | Controlled by `flags`; present when this bit is set. |
| title | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBusinessChatLink
```

Public access: `miniproto.raw.types.InputBusinessChatLink`.

## Result family

[`InputBusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-chat-link.md)

## Relationships

- Result family: [`InputBusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-chat-link.md)
- Accepted by: [`account.createBusinessChatLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/create-business-chat-link.md), [`account.editBusinessChatLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/edit-business-chat-link.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# chatInviteImporter

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-importer/

## Signature

```tl
chatInviteImporter#8c5adfd9 flags:# requested:flags.0?true via_chatlist:flags.3?true user_id:long date:int about:flags.2?string approved_by:flags.1?long = ChatInviteImporter;
```

## Result type

`ChatInviteImporter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| requested | flags.0?true | flags.0 | — |  |
| via_chatlist | flags.3?true | flags.3 | — |  |
| user_id | long | — | — |  |
| date | int | — | — |  |
| about | flags.2?string | flags.2 | — |  |
| approved_by | flags.1?long | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| requested | 0 | Controlled by `flags`; present when this bit is set. |
| via_chatlist | 3 | Controlled by `flags`; present when this bit is set. |
| about | 2 | Controlled by `flags`; present when this bit is set. |
| approved_by | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatInviteImporter
```

Public access: `miniproto.raw.types.ChatInviteImporter`.

## Result family

[`ChatInviteImporter`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-invite-importer.md)

## Relationships

- Result family: [`ChatInviteImporter`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-invite-importer.md)
- Accepted by: [`messages.chatInviteImporters`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-importers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

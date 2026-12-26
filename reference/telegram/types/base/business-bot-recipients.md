# businessBotRecipients

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/business-bot-recipients/

## Signature

```tl
businessBotRecipients#b88cf373 flags:# existing_chats:flags.0?true new_chats:flags.1?true contacts:flags.2?true non_contacts:flags.3?true exclude_selected:flags.5?true users:flags.4?Vector<long> exclude_users:flags.6?Vector<long> = BusinessBotRecipients;
```

## Result type

`BusinessBotRecipients`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| existing_chats | flags.0?true | flags.0 | — |  |
| new_chats | flags.1?true | flags.1 | — |  |
| contacts | flags.2?true | flags.2 | — |  |
| non_contacts | flags.3?true | flags.3 | — |  |
| exclude_selected | flags.5?true | flags.5 | — |  |
| users | flags.4?Vector<long> | flags.4 | — |  |
| exclude_users | flags.6?Vector<long> | flags.6 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| existing_chats | 0 | Controlled by `flags`; present when this bit is set. |
| new_chats | 1 | Controlled by `flags`; present when this bit is set. |
| contacts | 2 | Controlled by `flags`; present when this bit is set. |
| non_contacts | 3 | Controlled by `flags`; present when this bit is set. |
| exclude_selected | 5 | Controlled by `flags`; present when this bit is set. |
| users | 4 | Controlled by `flags`; present when this bit is set. |
| exclude_users | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessBotRecipients
```

Public access: `miniproto.raw.types.BusinessBotRecipients`.

## Result family

[`BusinessBotRecipients`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-bot-recipients.md)

## Relationships

- Result family: [`BusinessBotRecipients`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-bot-recipients.md)
- Accepted by: [`connectedBot`](https://edm115.github.io/miniproto/reference/telegram/types/base/connected-bot.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

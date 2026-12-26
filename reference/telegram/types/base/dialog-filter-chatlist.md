# dialogFilterChatlist

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter-chatlist/

## Signature

```tl
dialogFilterChatlist#96537bd7 flags:# has_my_invites:flags.26?true title_noanimate:flags.28?true id:int title:TextWithEntities emoticon:flags.25?string color:flags.27?int pinned_peers:Vector<InputPeer> include_peers:Vector<InputPeer> = DialogFilter;
```

## Result type

`DialogFilter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_my_invites | flags.26?true | flags.26 | — |  |
| title_noanimate | flags.28?true | flags.28 | — |  |
| id | int | — | — |  |
| title | TextWithEntities | — | — |  |
| emoticon | flags.25?string | flags.25 | — |  |
| color | flags.27?int | flags.27 | — |  |
| pinned_peers | Vector<InputPeer> | — | — |  |
| include_peers | Vector<InputPeer> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_my_invites | 26 | Controlled by `flags`; present when this bit is set. |
| title_noanimate | 28 | Controlled by `flags`; present when this bit is set. |
| emoticon | 25 | Controlled by `flags`; present when this bit is set. |
| color | 27 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DialogFilterChatlist
```

Public access: `miniproto.raw.types.DialogFilterChatlist`.

## Result family

[`DialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-filter.md)

## Relationships

- Result family: [`DialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-filter.md)
- Related constructors: [`dialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter.md), [`dialogFilterDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter-default.md)
- Accepted by: [`messages.updateDialogFilter()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/update-dialog-filter.md), [`chatlists.exportedChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-chatlist-invite.md), [`dialogFilterSuggested`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter-suggested.md), [`messages.dialogFilters`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialog-filters.md), [`updateDialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-dialog-filter.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

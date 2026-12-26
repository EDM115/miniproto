# dialogFilter

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter/

## Signature

```tl
dialogFilter#aa472651 flags:# contacts:flags.0?true non_contacts:flags.1?true groups:flags.2?true broadcasts:flags.3?true bots:flags.4?true exclude_muted:flags.11?true exclude_read:flags.12?true exclude_archived:flags.13?true title_noanimate:flags.28?true id:int title:TextWithEntities emoticon:flags.25?string color:flags.27?int pinned_peers:Vector<InputPeer> include_peers:Vector<InputPeer> exclude_peers:Vector<InputPeer> = DialogFilter;
```

## Result type

`DialogFilter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| contacts | flags.0?true | flags.0 | — |  |
| non_contacts | flags.1?true | flags.1 | — |  |
| groups | flags.2?true | flags.2 | — |  |
| broadcasts | flags.3?true | flags.3 | — |  |
| bots | flags.4?true | flags.4 | — |  |
| exclude_muted | flags.11?true | flags.11 | — |  |
| exclude_read | flags.12?true | flags.12 | — |  |
| exclude_archived | flags.13?true | flags.13 | — |  |
| title_noanimate | flags.28?true | flags.28 | — |  |
| id | int | — | — |  |
| title | TextWithEntities | — | — |  |
| emoticon | flags.25?string | flags.25 | — |  |
| color | flags.27?int | flags.27 | — |  |
| pinned_peers | Vector<InputPeer> | — | — |  |
| include_peers | Vector<InputPeer> | — | — |  |
| exclude_peers | Vector<InputPeer> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| contacts | 0 | Controlled by `flags`; present when this bit is set. |
| non_contacts | 1 | Controlled by `flags`; present when this bit is set. |
| groups | 2 | Controlled by `flags`; present when this bit is set. |
| broadcasts | 3 | Controlled by `flags`; present when this bit is set. |
| bots | 4 | Controlled by `flags`; present when this bit is set. |
| exclude_muted | 11 | Controlled by `flags`; present when this bit is set. |
| exclude_read | 12 | Controlled by `flags`; present when this bit is set. |
| exclude_archived | 13 | Controlled by `flags`; present when this bit is set. |
| title_noanimate | 28 | Controlled by `flags`; present when this bit is set. |
| emoticon | 25 | Controlled by `flags`; present when this bit is set. |
| color | 27 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DialogFilter
```

Public access: `miniproto.raw.types.DialogFilter`.

## Result family

[`DialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-filter.md)

## Relationships

- Result family: [`DialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/dialog-filter.md)
- Related constructors: [`dialogFilterChatlist`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter-chatlist.md), [`dialogFilterDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter-default.md)
- Accepted by: [`messages.updateDialogFilter()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/update-dialog-filter.md), [`chatlists.exportedChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-chatlist-invite.md), [`dialogFilterSuggested`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter-suggested.md), [`messages.dialogFilters`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialog-filters.md), [`updateDialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-dialog-filter.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

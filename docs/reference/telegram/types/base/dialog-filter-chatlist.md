---
title: "dialogFilterChatlist"
description: "Telegram type dialogFilterChatlist returning DialogFilter."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "dialogFilterChatlist"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x96537bd7"
---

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

[`DialogFilter`](/reference/telegram/types/results/dialog-filter/)

## Relationships

- Result family: [`DialogFilter`](/reference/telegram/types/results/dialog-filter/)
- Related constructors: [`dialogFilter`](/reference/telegram/types/base/dialog-filter/), [`dialogFilterDefault`](/reference/telegram/types/base/dialog-filter-default/)
- Accepted by: [`messages.updateDialogFilter()`](/reference/telegram/functions/messages/update-dialog-filter/), [`chatlists.exportedChatlistInvite`](/reference/telegram/types/chatlists/exported-chatlist-invite/), [`dialogFilterSuggested`](/reference/telegram/types/base/dialog-filter-suggested/), [`messages.dialogFilters`](/reference/telegram/types/messages/dialog-filters/), [`updateDialogFilter`](/reference/telegram/types/base/update-dialog-filter/)

[Schema sources](/reference/telegram/#provenance)

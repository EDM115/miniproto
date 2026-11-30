---
title: "dialogFolder"
description: "Telegram type dialogFolder returning Dialog."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "dialogFolder"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x71bd134c"
---

## Signature

```tl
dialogFolder#71bd134c flags:# pinned:flags.2?true folder:Folder peer:Peer top_message:int unread_muted_peers_count:int unread_unmuted_peers_count:int unread_muted_messages_count:int unread_unmuted_messages_count:int = Dialog;
```

## Result type

`Dialog`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pinned | flags.2?true | flags.2 | — |  |
| folder | Folder | — | — |  |
| peer | Peer | — | — |  |
| top_message | int | — | — |  |
| unread_muted_peers_count | int | — | — |  |
| unread_unmuted_peers_count | int | — | — |  |
| unread_muted_messages_count | int | — | — |  |
| unread_unmuted_messages_count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DialogFolder
```

Public access: `miniproto.raw.types.DialogFolder`.

## Result family

[`Dialog`](/reference/telegram/types/results/dialog/)

## Relationships

- Result family: [`Dialog`](/reference/telegram/types/results/dialog/)
- Related constructors: [`dialog`](/reference/telegram/types/base/dialog/), [`dialogCommunity`](/reference/telegram/types/base/dialog-community/)
- Accepted by: [`messages.dialogs`](/reference/telegram/types/messages/dialogs/), [`messages.dialogsSlice`](/reference/telegram/types/messages/dialogs-slice/), [`messages.peerDialogs`](/reference/telegram/types/messages/peer-dialogs/), [`updates.channelDifferenceTooLong`](/reference/telegram/types/updates/channel-difference-too-long/)

[Schema sources](/reference/telegram/#provenance)

---
title: "dialogPeerCommunity"
description: "Telegram type dialogPeerCommunity returning DialogPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "dialogPeerCommunity"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2f65c8e4"
---

## Signature

```tl
dialogPeerCommunity#2f65c8e4 community_id:long = DialogPeer;
```

## Result type

`DialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| community_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import DialogPeerCommunity
```

Public access: `miniproto.raw.types.DialogPeerCommunity`.

## Result family

[`DialogPeer`](/reference/telegram/types/results/dialog-peer/)

## Relationships

- Result family: [`DialogPeer`](/reference/telegram/types/results/dialog-peer/)
- Related constructors: [`dialogPeer`](/reference/telegram/types/base/dialog-peer/), [`dialogPeerFolder`](/reference/telegram/types/base/dialog-peer-folder/)
- Accepted by: [`updateDialogPinned`](/reference/telegram/types/base/update-dialog-pinned/), [`updateDialogUnreadMark`](/reference/telegram/types/base/update-dialog-unread-mark/), [`updatePinnedDialogs`](/reference/telegram/types/base/update-pinned-dialogs/), [`updatePinnedSavedDialogs`](/reference/telegram/types/base/update-pinned-saved-dialogs/), [`updateSavedDialogPinned`](/reference/telegram/types/base/update-saved-dialog-pinned/)
- Returned by: [`messages.getDialogUnreadMarks()`](/reference/telegram/functions/messages/get-dialog-unread-marks/)

[Schema sources](/reference/telegram/#provenance)

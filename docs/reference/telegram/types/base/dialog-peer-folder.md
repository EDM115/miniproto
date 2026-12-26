---
title: "dialogPeerFolder"
description: "Telegram type dialogPeerFolder returning DialogPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "dialogPeerFolder"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x514519e2"
---

## Signature

```tl
dialogPeerFolder#514519e2 folder_id:int = DialogPeer;
```

## Result type

`DialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| folder_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import DialogPeerFolder
```

Public access: `miniproto.raw.types.DialogPeerFolder`.

## Result family

[`DialogPeer`](/reference/telegram/types/results/dialog-peer/)

## Relationships

- Result family: [`DialogPeer`](/reference/telegram/types/results/dialog-peer/)
- Related constructors: [`dialogPeer`](/reference/telegram/types/base/dialog-peer/), [`dialogPeerCommunity`](/reference/telegram/types/base/dialog-peer-community/)
- Accepted by: [`updateDialogPinned`](/reference/telegram/types/base/update-dialog-pinned/), [`updateDialogUnreadMark`](/reference/telegram/types/base/update-dialog-unread-mark/), [`updatePinnedDialogs`](/reference/telegram/types/base/update-pinned-dialogs/), [`updatePinnedSavedDialogs`](/reference/telegram/types/base/update-pinned-saved-dialogs/), [`updateSavedDialogPinned`](/reference/telegram/types/base/update-saved-dialog-pinned/)
- Returned by: [`messages.getDialogUnreadMarks()`](/reference/telegram/functions/messages/get-dialog-unread-marks/)

[Schema sources](/reference/telegram/#provenance)

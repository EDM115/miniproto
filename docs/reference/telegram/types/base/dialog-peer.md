---
title: "dialogPeer"
description: "Telegram type dialogPeer returning DialogPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "dialogPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe56dbf05"
---

## Signature

```tl
dialogPeer#e56dbf05 peer:Peer = DialogPeer;
```

## Result type

`DialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |

## Python binding

```python
from miniproto.raw.types import DialogPeer
```

Public access: `miniproto.raw.types.DialogPeer`.

## Result family

[`DialogPeer`](/reference/telegram/types/results/dialog-peer/)

## Relationships

- Result family: [`DialogPeer`](/reference/telegram/types/results/dialog-peer/)
- Related constructors: [`dialogPeerCommunity`](/reference/telegram/types/base/dialog-peer-community/), [`dialogPeerFolder`](/reference/telegram/types/base/dialog-peer-folder/)
- Accepted by: [`updateDialogPinned`](/reference/telegram/types/base/update-dialog-pinned/), [`updateDialogUnreadMark`](/reference/telegram/types/base/update-dialog-unread-mark/), [`updatePinnedDialogs`](/reference/telegram/types/base/update-pinned-dialogs/), [`updatePinnedSavedDialogs`](/reference/telegram/types/base/update-pinned-saved-dialogs/), [`updateSavedDialogPinned`](/reference/telegram/types/base/update-saved-dialog-pinned/)
- Returned by: [`messages.getDialogUnreadMarks()`](/reference/telegram/functions/messages/get-dialog-unread-marks/)

[Schema sources](/reference/telegram/#provenance)

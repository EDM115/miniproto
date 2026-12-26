---
title: "inputDialogPeerFolder"
description: "Telegram type inputDialogPeerFolder returning InputDialogPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputDialogPeerFolder"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x64600527"
---

## Signature

```tl
inputDialogPeerFolder#64600527 folder_id:int = InputDialogPeer;
```

## Result type

`InputDialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| folder_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputDialogPeerFolder
```

Public access: `miniproto.raw.types.InputDialogPeerFolder`.

## Result family

[`InputDialogPeer`](/reference/telegram/types/results/input-dialog-peer/)

## Relationships

- Result family: [`InputDialogPeer`](/reference/telegram/types/results/input-dialog-peer/)
- Related constructors: [`inputDialogPeer`](/reference/telegram/types/base/input-dialog-peer/), [`inputDialogPeerCommunity`](/reference/telegram/types/base/input-dialog-peer-community/)
- Accepted by: [`messages.getPeerDialogs()`](/reference/telegram/functions/messages/get-peer-dialogs/), [`messages.markDialogUnread()`](/reference/telegram/functions/messages/mark-dialog-unread/), [`messages.reorderPinnedDialogs()`](/reference/telegram/functions/messages/reorder-pinned-dialogs/), [`messages.reorderPinnedSavedDialogs()`](/reference/telegram/functions/messages/reorder-pinned-saved-dialogs/), [`messages.toggleDialogPin()`](/reference/telegram/functions/messages/toggle-dialog-pin/), [`messages.toggleSavedDialogPin()`](/reference/telegram/functions/messages/toggle-saved-dialog-pin/)

[Schema sources](/reference/telegram/#provenance)

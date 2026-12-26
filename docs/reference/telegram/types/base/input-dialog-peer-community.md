---
title: "inputDialogPeerCommunity"
description: "Telegram type inputDialogPeerCommunity returning InputDialogPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputDialogPeerCommunity"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x69ef72c4"
---

## Signature

```tl
inputDialogPeerCommunity#69ef72c4 community:InputChannel = InputDialogPeer;
```

## Result type

`InputDialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| community | InputChannel | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputDialogPeerCommunity
```

Public access: `miniproto.raw.types.InputDialogPeerCommunity`.

## Result family

[`InputDialogPeer`](/reference/telegram/types/results/input-dialog-peer/)

## Relationships

- Result family: [`InputDialogPeer`](/reference/telegram/types/results/input-dialog-peer/)
- Related constructors: [`inputDialogPeer`](/reference/telegram/types/base/input-dialog-peer/), [`inputDialogPeerFolder`](/reference/telegram/types/base/input-dialog-peer-folder/)
- Accepted by: [`messages.getPeerDialogs()`](/reference/telegram/functions/messages/get-peer-dialogs/), [`messages.markDialogUnread()`](/reference/telegram/functions/messages/mark-dialog-unread/), [`messages.reorderPinnedDialogs()`](/reference/telegram/functions/messages/reorder-pinned-dialogs/), [`messages.reorderPinnedSavedDialogs()`](/reference/telegram/functions/messages/reorder-pinned-saved-dialogs/), [`messages.toggleDialogPin()`](/reference/telegram/functions/messages/toggle-dialog-pin/), [`messages.toggleSavedDialogPin()`](/reference/telegram/functions/messages/toggle-saved-dialog-pin/)

[Schema sources](/reference/telegram/#provenance)

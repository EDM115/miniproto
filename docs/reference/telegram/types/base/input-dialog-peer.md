---
title: "inputDialogPeer"
description: "Telegram type inputDialogPeer returning InputDialogPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputDialogPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfcaafeb7"
---

## Signature

```tl
inputDialogPeer#fcaafeb7 peer:InputPeer = InputDialogPeer;
```

## Result type

`InputDialogPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputDialogPeer
```

Public access: `miniproto.raw.types.InputDialogPeer`.

## Result family

[`InputDialogPeer`](/reference/telegram/types/results/input-dialog-peer/)

## Relationships

- Result family: [`InputDialogPeer`](/reference/telegram/types/results/input-dialog-peer/)
- Related constructors: [`inputDialogPeerCommunity`](/reference/telegram/types/base/input-dialog-peer-community/), [`inputDialogPeerFolder`](/reference/telegram/types/base/input-dialog-peer-folder/)
- Accepted by: [`messages.getPeerDialogs()`](/reference/telegram/functions/messages/get-peer-dialogs/), [`messages.markDialogUnread()`](/reference/telegram/functions/messages/mark-dialog-unread/), [`messages.reorderPinnedDialogs()`](/reference/telegram/functions/messages/reorder-pinned-dialogs/), [`messages.reorderPinnedSavedDialogs()`](/reference/telegram/functions/messages/reorder-pinned-saved-dialogs/), [`messages.toggleDialogPin()`](/reference/telegram/functions/messages/toggle-dialog-pin/), [`messages.toggleSavedDialogPin()`](/reference/telegram/functions/messages/toggle-saved-dialog-pin/)

[Schema sources](/reference/telegram/#provenance)

---
title: "inputChatlistDialogFilter"
description: "Telegram type inputChatlistDialogFilter returning InputChatlist."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputChatlistDialogFilter"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf3e0da33"
---

## Signature

```tl
inputChatlistDialogFilter#f3e0da33 filter_id:int = InputChatlist;
```

## Result type

`InputChatlist`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| filter_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputChatlistDialogFilter
```

Public access: `miniproto.raw.types.InputChatlistDialogFilter`.

## Result family

[`InputChatlist`](/reference/telegram/types/results/input-chatlist/)

## Relationships

- Result family: [`InputChatlist`](/reference/telegram/types/results/input-chatlist/)
- Accepted by: [`chatlists.deleteExportedInvite()`](/reference/telegram/functions/chatlists/delete-exported-invite/), [`chatlists.editExportedInvite()`](/reference/telegram/functions/chatlists/edit-exported-invite/), [`chatlists.exportChatlistInvite()`](/reference/telegram/functions/chatlists/export-chatlist-invite/), [`chatlists.getChatlistUpdates()`](/reference/telegram/functions/chatlists/get-chatlist-updates/), [`chatlists.getExportedInvites()`](/reference/telegram/functions/chatlists/get-exported-invites/), [`chatlists.getLeaveChatlistSuggestions()`](/reference/telegram/functions/chatlists/get-leave-chatlist-suggestions/), [`chatlists.hideChatlistUpdates()`](/reference/telegram/functions/chatlists/hide-chatlist-updates/), [`chatlists.joinChatlistUpdates()`](/reference/telegram/functions/chatlists/join-chatlist-updates/), [`chatlists.leaveChatlist()`](/reference/telegram/functions/chatlists/leave-chatlist/)

[Schema sources](/reference/telegram/#provenance)

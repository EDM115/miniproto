---
title: "inputChatPhoto"
description: "Telegram type inputChatPhoto returning InputChatPhoto."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputChatPhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8953ad37"
---

## Signature

```tl
inputChatPhoto#8953ad37 id:InputPhoto = InputChatPhoto;
```

## Result type

`InputChatPhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | InputPhoto | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputChatPhoto
```

Public access: `miniproto.raw.types.InputChatPhoto`.

## Result family

[`InputChatPhoto`](/reference/telegram/types/results/input-chat-photo/)

## Relationships

- Result family: [`InputChatPhoto`](/reference/telegram/types/results/input-chat-photo/)
- Related constructors: [`inputChatPhotoEmpty`](/reference/telegram/types/base/input-chat-photo-empty/), [`inputChatUploadedPhoto`](/reference/telegram/types/base/input-chat-uploaded-photo/)
- Accepted by: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`messages.editChatPhoto()`](/reference/telegram/functions/messages/edit-chat-photo/)

[Schema sources](/reference/telegram/#provenance)

---
title: "inputChatUploadedPhoto"
description: "Telegram type inputChatUploadedPhoto returning InputChatPhoto."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputChatUploadedPhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbdcdaec0"
---

## Signature

```tl
inputChatUploadedPhoto#bdcdaec0 flags:# file:flags.0?InputFile video:flags.1?InputFile video_start_ts:flags.2?double video_emoji_markup:flags.3?VideoSize = InputChatPhoto;
```

## Result type

`InputChatPhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| file | flags.0?InputFile | flags.0 | — |  |
| video | flags.1?InputFile | flags.1 | — |  |
| video_start_ts | flags.2?double | flags.2 | — |  |
| video_emoji_markup | flags.3?VideoSize | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| file | 0 | Controlled by `flags`; present when this bit is set. |
| video | 1 | Controlled by `flags`; present when this bit is set. |
| video_start_ts | 2 | Controlled by `flags`; present when this bit is set. |
| video_emoji_markup | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputChatUploadedPhoto
```

Public access: `miniproto.raw.types.InputChatUploadedPhoto`.

## Result family

[`InputChatPhoto`](/reference/telegram/types/results/input-chat-photo/)

## Relationships

- Result family: [`InputChatPhoto`](/reference/telegram/types/results/input-chat-photo/)
- Related constructors: [`inputChatPhoto`](/reference/telegram/types/base/input-chat-photo/), [`inputChatPhotoEmpty`](/reference/telegram/types/base/input-chat-photo-empty/)
- Accepted by: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`messages.editChatPhoto()`](/reference/telegram/functions/messages/edit-chat-photo/)

[Schema sources](/reference/telegram/#provenance)

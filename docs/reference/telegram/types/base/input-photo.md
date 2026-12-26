---
title: "inputPhoto"
description: "Telegram type inputPhoto returning InputPhoto."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3bb3b94a"
---

## Signature

```tl
inputPhoto#3bb3b94a id:long access_hash:long file_reference:bytes = InputPhoto;
```

## Result type

`InputPhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| file_reference | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPhoto
```

Public access: `miniproto.raw.types.InputPhoto`.

## Result family

[`InputPhoto`](/reference/telegram/types/results/input-photo/)

## Relationships

- Result family: [`InputPhoto`](/reference/telegram/types/results/input-photo/)
- Related constructors: [`inputPhotoEmpty`](/reference/telegram/types/base/input-photo-empty/)
- Accepted by: [`account.reportProfilePhoto()`](/reference/telegram/functions/account/report-profile-photo/), [`photos.deletePhotos()`](/reference/telegram/functions/photos/delete-photos/), [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/), [`inputBotInlineResultPhoto`](/reference/telegram/types/base/input-bot-inline-result-photo/), [`inputChatPhoto`](/reference/telegram/types/base/input-chat-photo/), [`inputMediaDocument`](/reference/telegram/types/base/input-media-document/), [`inputMediaDocumentExternal`](/reference/telegram/types/base/input-media-document-external/), [`inputMediaPhoto`](/reference/telegram/types/base/input-media-photo/), [`inputMediaUploadedDocument`](/reference/telegram/types/base/input-media-uploaded-document/), [`inputRichFilePhoto`](/reference/telegram/types/base/input-rich-file-photo/), [`inputRichMessage`](/reference/telegram/types/base/input-rich-message/), [`inputStickeredMediaPhoto`](/reference/telegram/types/base/input-stickered-media-photo/)

[Schema sources](/reference/telegram/#provenance)

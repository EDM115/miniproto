---
title: "inputMediaDocument"
description: "Telegram type inputMediaDocument returning InputMedia."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputMediaDocument"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa8763ab5"
---

## Signature

```tl
inputMediaDocument#a8763ab5 flags:# spoiler:flags.2?true id:InputDocument video_cover:flags.3?InputPhoto video_timestamp:flags.4?int ttl_seconds:flags.0?int query:flags.1?string = InputMedia;
```

## Result type

`InputMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| spoiler | flags.2?true | flags.2 | — |  |
| id | InputDocument | — | — |  |
| video_cover | flags.3?InputPhoto | flags.3 | — |  |
| video_timestamp | flags.4?int | flags.4 | — |  |
| ttl_seconds | flags.0?int | flags.0 | — |  |
| query | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| spoiler | 2 | Controlled by `flags`; present when this bit is set. |
| video_cover | 3 | Controlled by `flags`; present when this bit is set. |
| video_timestamp | 4 | Controlled by `flags`; present when this bit is set. |
| ttl_seconds | 0 | Controlled by `flags`; present when this bit is set. |
| query | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputMediaDocument
```

Public access: `miniproto.raw.types.InputMediaDocument`.

## Result family

[`InputMedia`](/reference/telegram/types/results/input-media/)

## Relationships

- Result family: [`InputMedia`](/reference/telegram/types/results/input-media/)
- Related constructors: [`inputMediaContact`](/reference/telegram/types/base/input-media-contact/), [`inputMediaDice`](/reference/telegram/types/base/input-media-dice/), [`inputMediaDocumentExternal`](/reference/telegram/types/base/input-media-document-external/), [`inputMediaEmpty`](/reference/telegram/types/base/input-media-empty/), [`inputMediaGame`](/reference/telegram/types/base/input-media-game/), [`inputMediaGeoLive`](/reference/telegram/types/base/input-media-geo-live/), [`inputMediaGeoPoint`](/reference/telegram/types/base/input-media-geo-point/), [`inputMediaInvoice`](/reference/telegram/types/base/input-media-invoice/), [`inputMediaPaidMedia`](/reference/telegram/types/base/input-media-paid-media/), [`inputMediaPhoto`](/reference/telegram/types/base/input-media-photo/), [`inputMediaPhotoExternal`](/reference/telegram/types/base/input-media-photo-external/), [`inputMediaPoll`](/reference/telegram/types/base/input-media-poll/), [`inputMediaStakeDice`](/reference/telegram/types/base/input-media-stake-dice/), [`inputMediaStory`](/reference/telegram/types/base/input-media-story/), [`inputMediaTodo`](/reference/telegram/types/base/input-media-todo/), [`inputMediaUploadedDocument`](/reference/telegram/types/base/input-media-uploaded-document/), [`inputMediaUploadedPhoto`](/reference/telegram/types/base/input-media-uploaded-photo/), [`inputMediaVenue`](/reference/telegram/types/base/input-media-venue/), [`inputMediaWebPage`](/reference/telegram/types/base/input-media-web-page/), [`inputMediaWidget`](/reference/telegram/types/base/input-media-widget/), [`inputMediaWidgetId`](/reference/telegram/types/base/input-media-widget-id/)
- Accepted by: [`bots.addPreviewMedia()`](/reference/telegram/functions/bots/add-preview-media/), [`bots.deletePreviewMedia()`](/reference/telegram/functions/bots/delete-preview-media/), [`bots.editPreviewMedia()`](/reference/telegram/functions/bots/edit-preview-media/), [`bots.reorderPreviewMedias()`](/reference/telegram/functions/bots/reorder-preview-medias/), [`ephemeral.editMessage()`](/reference/telegram/functions/ephemeral/edit-message/), [`ephemeral.sendMessage()`](/reference/telegram/functions/ephemeral/send-message/), [`messages.editInlineBotMessage()`](/reference/telegram/functions/messages/edit-inline-bot-message/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.saveDraft()`](/reference/telegram/functions/messages/save-draft/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.uploadImportedMedia()`](/reference/telegram/functions/messages/upload-imported-media/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/), [`payments.exportInvoice()`](/reference/telegram/functions/payments/export-invoice/), [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/), [`draftMessage`](/reference/telegram/types/base/draft-message/), [`inputMediaInvoice`](/reference/telegram/types/base/input-media-invoice/), [`inputMediaPaidMedia`](/reference/telegram/types/base/input-media-paid-media/), [`inputMediaPoll`](/reference/telegram/types/base/input-media-poll/), [`inputPollAnswer`](/reference/telegram/types/base/input-poll-answer/), [`inputSingleMedia`](/reference/telegram/types/base/input-single-media/)

[Schema sources](/reference/telegram/#provenance)

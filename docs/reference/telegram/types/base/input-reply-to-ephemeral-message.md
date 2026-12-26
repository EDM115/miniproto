---
title: "inputReplyToEphemeralMessage"
description: "Telegram type inputReplyToEphemeralMessage returning InputReplyTo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputReplyToEphemeralMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4119b95e"
---

## Signature

```tl
inputReplyToEphemeralMessage#4119b95e id:int = InputReplyTo;
```

## Result type

`InputReplyTo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputReplyToEphemeralMessage
```

Public access: `miniproto.raw.types.InputReplyToEphemeralMessage`.

## Result family

[`InputReplyTo`](/reference/telegram/types/results/input-reply-to/)

## Relationships

- Result family: [`InputReplyTo`](/reference/telegram/types/results/input-reply-to/)
- Related constructors: [`inputReplyToMessage`](/reference/telegram/types/base/input-reply-to-message/), [`inputReplyToMonoForum`](/reference/telegram/types/base/input-reply-to-mono-forum/), [`inputReplyToStory`](/reference/telegram/types/base/input-reply-to-story/)
- Accepted by: [`ephemeral.sendMessage()`](/reference/telegram/functions/ephemeral/send-message/), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.prolongWebView()`](/reference/telegram/functions/messages/prolong-web-view/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/), [`messages.saveDraft()`](/reference/telegram/functions/messages/save-draft/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`messages.sendScreenshotNotification()`](/reference/telegram/functions/messages/send-screenshot-notification/), [`draftMessage`](/reference/telegram/types/base/draft-message/)

[Schema sources](/reference/telegram/#provenance)

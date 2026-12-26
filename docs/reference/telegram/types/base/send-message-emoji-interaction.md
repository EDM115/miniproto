---
title: "sendMessageEmojiInteraction"
description: "Telegram type sendMessageEmojiInteraction returning SendMessageAction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "sendMessageEmojiInteraction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x25972bcb"
---

## Signature

```tl
sendMessageEmojiInteraction#25972bcb emoticon:string msg_id:int interaction:DataJSON = SendMessageAction;
```

## Result type

`SendMessageAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — |  |
| msg_id | int | — | — |  |
| interaction | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import SendMessageEmojiInteraction
```

Public access: `miniproto.raw.types.SendMessageEmojiInteraction`.

## Result family

[`SendMessageAction`](/reference/telegram/types/results/send-message-action/)

## Relationships

- Result family: [`SendMessageAction`](/reference/telegram/types/results/send-message-action/)
- Related constructors: [`inputSendMessageRichMessageDraftAction`](/reference/telegram/types/base/input-send-message-rich-message-draft-action/), [`sendMessageCancelAction`](/reference/telegram/types/base/send-message-cancel-action/), [`sendMessageChooseContactAction`](/reference/telegram/types/base/send-message-choose-contact-action/), [`sendMessageChooseStickerAction`](/reference/telegram/types/base/send-message-choose-sticker-action/), [`sendMessageEmojiInteractionSeen`](/reference/telegram/types/base/send-message-emoji-interaction-seen/), [`sendMessageGamePlayAction`](/reference/telegram/types/base/send-message-game-play-action/), [`sendMessageGeoLocationAction`](/reference/telegram/types/base/send-message-geo-location-action/), [`sendMessageHistoryImportAction`](/reference/telegram/types/base/send-message-history-import-action/), [`sendMessageRecordAudioAction`](/reference/telegram/types/base/send-message-record-audio-action/), [`sendMessageRecordRoundAction`](/reference/telegram/types/base/send-message-record-round-action/), [`sendMessageRecordVideoAction`](/reference/telegram/types/base/send-message-record-video-action/), [`sendMessageRichMessageDraftAction`](/reference/telegram/types/base/send-message-rich-message-draft-action/), [`sendMessageStopDraftAction`](/reference/telegram/types/base/send-message-stop-draft-action/), [`sendMessageTextDraftAction`](/reference/telegram/types/base/send-message-text-draft-action/), [`sendMessageTypingAction`](/reference/telegram/types/base/send-message-typing-action/), [`sendMessageUploadAudioAction`](/reference/telegram/types/base/send-message-upload-audio-action/), [`sendMessageUploadDocumentAction`](/reference/telegram/types/base/send-message-upload-document-action/), [`sendMessageUploadPhotoAction`](/reference/telegram/types/base/send-message-upload-photo-action/), [`sendMessageUploadRoundAction`](/reference/telegram/types/base/send-message-upload-round-action/), [`sendMessageUploadVideoAction`](/reference/telegram/types/base/send-message-upload-video-action/), [`speakingInGroupCallAction`](/reference/telegram/types/base/speaking-in-group-call-action/)
- Accepted by: [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`updateChannelUserTyping`](/reference/telegram/types/base/update-channel-user-typing/), [`updateChatUserTyping`](/reference/telegram/types/base/update-chat-user-typing/), [`updateUserTyping`](/reference/telegram/types/base/update-user-typing/)

[Schema sources](/reference/telegram/#provenance)

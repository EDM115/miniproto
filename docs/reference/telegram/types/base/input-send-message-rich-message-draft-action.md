---
title: "inputSendMessageRichMessageDraftAction"
description: "Telegram type inputSendMessageRichMessageDraftAction returning SendMessageAction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputSendMessageRichMessageDraftAction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa937c7be"
---

## Signature

```tl
inputSendMessageRichMessageDraftAction#a937c7be flags:# can_stop:flags.0?true keep_on_stop:flags.1?true random_id:long rich_message:InputRichMessage = SendMessageAction;
```

## Result type

`SendMessageAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_stop | flags.0?true | flags.0 | — |  |
| keep_on_stop | flags.1?true | flags.1 | — |  |
| random_id | long | — | — |  |
| rich_message | InputRichMessage | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_stop | 0 | Controlled by `flags`; present when this bit is set. |
| keep_on_stop | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputSendMessageRichMessageDraftAction
```

Public access: `miniproto.raw.types.InputSendMessageRichMessageDraftAction`.

## Result family

[`SendMessageAction`](/reference/telegram/types/results/send-message-action/)

## Relationships

- Result family: [`SendMessageAction`](/reference/telegram/types/results/send-message-action/)
- Related constructors: [`sendMessageCancelAction`](/reference/telegram/types/base/send-message-cancel-action/), [`sendMessageChooseContactAction`](/reference/telegram/types/base/send-message-choose-contact-action/), [`sendMessageChooseStickerAction`](/reference/telegram/types/base/send-message-choose-sticker-action/), [`sendMessageEmojiInteraction`](/reference/telegram/types/base/send-message-emoji-interaction/), [`sendMessageEmojiInteractionSeen`](/reference/telegram/types/base/send-message-emoji-interaction-seen/), [`sendMessageGamePlayAction`](/reference/telegram/types/base/send-message-game-play-action/), [`sendMessageGeoLocationAction`](/reference/telegram/types/base/send-message-geo-location-action/), [`sendMessageHistoryImportAction`](/reference/telegram/types/base/send-message-history-import-action/), [`sendMessageRecordAudioAction`](/reference/telegram/types/base/send-message-record-audio-action/), [`sendMessageRecordRoundAction`](/reference/telegram/types/base/send-message-record-round-action/), [`sendMessageRecordVideoAction`](/reference/telegram/types/base/send-message-record-video-action/), [`sendMessageRichMessageDraftAction`](/reference/telegram/types/base/send-message-rich-message-draft-action/), [`sendMessageStopDraftAction`](/reference/telegram/types/base/send-message-stop-draft-action/), [`sendMessageTextDraftAction`](/reference/telegram/types/base/send-message-text-draft-action/), [`sendMessageTypingAction`](/reference/telegram/types/base/send-message-typing-action/), [`sendMessageUploadAudioAction`](/reference/telegram/types/base/send-message-upload-audio-action/), [`sendMessageUploadDocumentAction`](/reference/telegram/types/base/send-message-upload-document-action/), [`sendMessageUploadPhotoAction`](/reference/telegram/types/base/send-message-upload-photo-action/), [`sendMessageUploadRoundAction`](/reference/telegram/types/base/send-message-upload-round-action/), [`sendMessageUploadVideoAction`](/reference/telegram/types/base/send-message-upload-video-action/), [`speakingInGroupCallAction`](/reference/telegram/types/base/speaking-in-group-call-action/)
- Accepted by: [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`updateChannelUserTyping`](/reference/telegram/types/base/update-channel-user-typing/), [`updateChatUserTyping`](/reference/telegram/types/base/update-chat-user-typing/), [`updateUserTyping`](/reference/telegram/types/base/update-user-typing/)

[Schema sources](/reference/telegram/#provenance)

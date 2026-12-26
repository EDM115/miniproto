# inputSendMessageRichMessageDraftAction

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-send-message-rich-message-draft-action/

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

[`SendMessageAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/send-message-action.md)

## Relationships

- Result family: [`SendMessageAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/send-message-action.md)
- Related constructors: [`sendMessageCancelAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-cancel-action.md), [`sendMessageChooseContactAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-choose-contact-action.md), [`sendMessageChooseStickerAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-choose-sticker-action.md), [`sendMessageEmojiInteraction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-emoji-interaction.md), [`sendMessageEmojiInteractionSeen`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-emoji-interaction-seen.md), [`sendMessageGamePlayAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-game-play-action.md), [`sendMessageGeoLocationAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-geo-location-action.md), [`sendMessageHistoryImportAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-history-import-action.md), [`sendMessageRecordAudioAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-record-audio-action.md), [`sendMessageRecordRoundAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-record-round-action.md), [`sendMessageRecordVideoAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-record-video-action.md), [`sendMessageRichMessageDraftAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-rich-message-draft-action.md), [`sendMessageStopDraftAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-stop-draft-action.md), [`sendMessageTextDraftAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-text-draft-action.md), [`sendMessageTypingAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-typing-action.md), [`sendMessageUploadAudioAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-upload-audio-action.md), [`sendMessageUploadDocumentAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-upload-document-action.md), [`sendMessageUploadPhotoAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-upload-photo-action.md), [`sendMessageUploadRoundAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-upload-round-action.md), [`sendMessageUploadVideoAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-upload-video-action.md), [`speakingInGroupCallAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/speaking-in-group-call-action.md)
- Accepted by: [`messages.setTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-typing.md), [`updateChannelUserTyping`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-user-typing.md), [`updateChatUserTyping`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-chat-user-typing.md), [`updateUserTyping`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-user-typing.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

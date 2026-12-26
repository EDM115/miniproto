# messages.getWebPagePreview()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-web-page-preview/

## Signature

```tl
messages.getWebPagePreview#570d6f6f flags:# message:string entities:flags.3?Vector<MessageEntity> = messages.WebPagePreview;
```

## Result type

`messages.WebPagePreview`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| message | string | — | — |  |
| entities | flags.3?Vector<MessageEntity> | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| entities | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetWebPagePreview
```

Public access: `miniproto.raw.functions.MessagesGetWebPagePreview`.

## Result family

[`messages.WebPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-web-page-preview.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`ENTITY_BOUNDS_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/entity-bounds-invalid.md) | A specified [entity offset or length](https://core.telegram.org/api/entities#entity-length) is invalid, see [here &raquo;](https://core.telegram.org/api/entities#entity-length) for info on how to properly compute the entity offset/length. |
| 400 | [`MESSAGE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/message-empty.md) | The provided message is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`MessageEntity`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-entity.md)
Known selected constructors: [`inputMessageEntityMentionName`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-entity-mention-name.md), [`messageEntityBankCard`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-bank-card.md), [`messageEntityBlockquote`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-blockquote.md), [`messageEntityBold`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-bold.md), [`messageEntityBotCommand`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-bot-command.md), [`messageEntityCashtag`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-cashtag.md), [`messageEntityCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-code.md), [`messageEntityCustomEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-custom-emoji.md), [`messageEntityDiffDelete`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-diff-delete.md), [`messageEntityDiffInsert`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-diff-insert.md), [`messageEntityDiffReplace`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-diff-replace.md), [`messageEntityEmail`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-email.md), [`messageEntityFormattedDate`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-formatted-date.md), [`messageEntityHashtag`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-hashtag.md), [`messageEntityItalic`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-italic.md), [`messageEntityMention`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-mention.md), [`messageEntityMentionName`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-mention-name.md), [`messageEntityPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-phone.md), [`messageEntityPre`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-pre.md), [`messageEntitySpoiler`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-spoiler.md), [`messageEntityStrike`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-strike.md), [`messageEntityTextUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-text-url.md), [`messageEntityTonAddress`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-ton-address.md), [`messageEntityUnderline`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-underline.md), [`messageEntityUnknown`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-unknown.md), [`messageEntityUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-url.md)

## Returned types

[`messages.WebPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-web-page-preview.md)
Known selected constructors: [`messages.webPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview.md)

## Related methods

[`ephemeral.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/edit-message.md), [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`help.editUserInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/edit-user-info.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`stories.startLive()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/start-live.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

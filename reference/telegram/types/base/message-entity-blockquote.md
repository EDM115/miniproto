# messageEntityBlockquote

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-blockquote/

## Signature

```tl
messageEntityBlockquote#f1ccaaac flags:# collapsed:flags.0?true offset:int length:int = MessageEntity;
```

## Result type

`MessageEntity`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| collapsed | flags.0?true | flags.0 | — |  |
| offset | int | — | — |  |
| length | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| collapsed | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageEntityBlockquote
```

Public access: `miniproto.raw.types.MessageEntityBlockquote`.

## Result family

[`MessageEntity`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-entity.md)

## Relationships

- Result family: [`MessageEntity`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-entity.md)
- Related constructors: [`inputMessageEntityMentionName`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-entity-mention-name.md), [`messageEntityBankCard`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-bank-card.md), [`messageEntityBold`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-bold.md), [`messageEntityBotCommand`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-bot-command.md), [`messageEntityCashtag`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-cashtag.md), [`messageEntityCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-code.md), [`messageEntityCustomEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-custom-emoji.md), [`messageEntityDiffDelete`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-diff-delete.md), [`messageEntityDiffInsert`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-diff-insert.md), [`messageEntityDiffReplace`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-diff-replace.md), [`messageEntityEmail`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-email.md), [`messageEntityFormattedDate`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-formatted-date.md), [`messageEntityHashtag`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-hashtag.md), [`messageEntityItalic`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-italic.md), [`messageEntityMention`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-mention.md), [`messageEntityMentionName`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-mention-name.md), [`messageEntityPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-phone.md), [`messageEntityPre`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-pre.md), [`messageEntitySpoiler`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-spoiler.md), [`messageEntityStrike`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-strike.md), [`messageEntityTextUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-text-url.md), [`messageEntityTonAddress`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-ton-address.md), [`messageEntityUnderline`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-underline.md), [`messageEntityUnknown`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-unknown.md), [`messageEntityUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-entity-url.md)
- Accepted by: [`ephemeral.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/edit-message.md), [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`help.editUserInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/edit-user-info.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.getWebPagePreview()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-web-page-preview.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`stories.startLive()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/start-live.md), [`account.resolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/resolved-business-chat-links.md), [`botInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-auto.md), [`botInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-web-page.md), [`botInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-text.md), [`botInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-widget.md), [`businessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/base/business-chat-link.md), [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md), [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`help.appUpdate`](https://edm115.github.io/miniproto/reference/telegram/types/help/app-update.md), [`help.deepLinkInfo`](https://edm115.github.io/miniproto/reference/telegram/types/help/deep-link-info.md), [`help.premiumPromo`](https://edm115.github.io/miniproto/reference/telegram/types/help/premium-promo.md), [`help.termsOfService`](https://edm115.github.io/miniproto/reference/telegram/types/help/terms-of-service.md), [`help.userInfo`](https://edm115.github.io/miniproto/reference/telegram/types/help/user-info.md), [`inputBotInlineMessageMediaAuto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-auto.md), [`inputBotInlineMessageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-web-page.md), [`inputBotInlineMessageText`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-text.md), [`inputBotInlineMessageWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget.md), [`inputBotInlineMessageWidgetId`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-widget-id.md), [`inputBusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-business-chat-link.md), [`inputMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-poll.md), [`inputReplyToMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-message.md), [`inputSingleMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-single-media.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header.md), [`pollResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-results.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`textWithEntities`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-with-entities.md), [`updateServiceNotification`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-service-notification.md), [`updateShortChatMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-chat-message.md), [`updateShortMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-message.md), [`updateShortSentMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-sent-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

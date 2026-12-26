# messages.composeMessageWithAI()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-message-with-ai/

## Signature

```tl
messages.composeMessageWithAI#daecc589 flags:# proofread:flags.0?true emojify:flags.3?true text:TextWithEntities translate_to_lang:flags.1?string tone:flags.2?InputAiComposeTone = messages.ComposedMessageWithAI;
```

## Result type

`messages.ComposedMessageWithAI`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| proofread | flags.0?true | flags.0 | — |  |
| emojify | flags.3?true | flags.3 | — |  |
| text | TextWithEntities | — | — |  |
| translate_to_lang | flags.1?string | flags.1 | — |  |
| tone | flags.2?InputAiComposeTone | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| proofread | 0 | Controlled by `flags`; present when this bit is set. |
| emojify | 3 | Controlled by `flags`; present when this bit is set. |
| translate_to_lang | 1 | Controlled by `flags`; present when this bit is set. |
| tone | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesComposeMessageWithAI
```

Public access: `miniproto.raw.functions.MessagesComposeMessageWithAI`.

## Result family

[`messages.ComposedMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-composed-message-with-ai.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AICOMPOSE_FLOOD_PREMIUM`](https://edm115.github.io/miniproto/reference/telegram/errors/aicompose-flood-premium.md) | You've reached the daily limit of AI text transformations, upgrade to [Telegram Premium](https://core.telegram.org/api/premium) to get **50x** times more AI text transformations per day! |
| 400 | [`AI_COMPOSE_TASK_MISSING`](https://edm115.github.io/miniproto/reference/telegram/errors/ai-compose-task-missing.md) | No AI task was specified. The caller must provide at least one of: proofread, translate (with a target language), tone, or emojify. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`MESSAGE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/message-empty.md) | The provided message is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 500 | [`AICOMPOSE_TIMEOUT`](https://edm115.github.io/miniproto/reference/telegram/errors/aicompose-timeout.md) | A timeout occurred while composing the message. |

## Accepted types

[`InputAiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ai-compose-tone.md), [`TextWithEntities`](https://edm115.github.io/miniproto/reference/telegram/types/results/text-with-entities.md)
Known selected constructors: [`inputAiComposeToneDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-default.md), [`inputAiComposeToneID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-id.md), [`inputAiComposeToneSingleUse`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-single-use.md), [`inputAiComposeToneSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ai-compose-tone-slug.md), [`textWithEntities`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-with-entities.md)

## Returned types

[`messages.ComposedMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-composed-message-with-ai.md)
Known selected constructors: [`messages.composedMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/messages/composed-message-with-ai.md)

## Related methods

[`aicompose.deleteTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/delete-tone.md), [`aicompose.getTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone.md), [`aicompose.getToneExample()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone-example.md), [`aicompose.saveTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/save-tone.md), [`aicompose.updateTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/update-tone.md), [`bots.setCustomVerification()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-custom-verification.md), [`contacts.addContact()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/add-contact.md), [`contacts.updateContactNote()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/update-contact-note.md), [`messages.composeRichMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-rich-message-with-ai.md), [`messages.editFactCheck()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-fact-check.md), [`messages.summarizeText()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/summarize-text.md), [`messages.translateText()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/translate-text.md), [`payments.buyStarGiftOnchain()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/buy-star-gift-onchain.md), [`phone.sendGroupCallMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-group-call-message.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

---
title: "ephemeralMessage"
description: "Telegram type ephemeralMessage returning EphemeralMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "ephemeralMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xdd27bee9"
---

## Signature

```tl
ephemeralMessage#dd27bee9 flags:# out:flags.0?true welcome_template:flags.5?true invert_media:flags.7?true noforwards:flags.12?true id:int from_id:Peer peer_id:flags.9?Peer receiver_id:long top_msg_id:flags.1?int date:int message:string entities:flags.2?Vector<MessageEntity> media:flags.3?MessageMedia reply_markup:flags.4?ReplyMarkup reply_to:flags.6?MessageReplyHeader rich_message:flags.8?RichMessage chat_instance:flags.10?long anchor_msg_id:flags.11?int = EphemeralMessage;
```

## Result type

`EphemeralMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| out | flags.0?true | flags.0 | — |  |
| welcome_template | flags.5?true | flags.5 | — |  |
| invert_media | flags.7?true | flags.7 | — |  |
| noforwards | flags.12?true | flags.12 | — |  |
| id | int | — | — |  |
| from_id | Peer | — | — |  |
| peer_id | flags.9?Peer | flags.9 | — |  |
| receiver_id | long | — | — |  |
| top_msg_id | flags.1?int | flags.1 | — |  |
| date | int | — | — |  |
| message | string | — | — |  |
| entities | flags.2?Vector<MessageEntity> | flags.2 | — |  |
| media | flags.3?MessageMedia | flags.3 | — |  |
| reply_markup | flags.4?ReplyMarkup | flags.4 | — |  |
| reply_to | flags.6?MessageReplyHeader | flags.6 | — |  |
| rich_message | flags.8?RichMessage | flags.8 | — |  |
| chat_instance | flags.10?long | flags.10 | — |  |
| anchor_msg_id | flags.11?int | flags.11 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| out | 0 | Controlled by `flags`; present when this bit is set. |
| welcome_template | 5 | Controlled by `flags`; present when this bit is set. |
| invert_media | 7 | Controlled by `flags`; present when this bit is set. |
| noforwards | 12 | Controlled by `flags`; present when this bit is set. |
| peer_id | 9 | Controlled by `flags`; present when this bit is set. |
| top_msg_id | 1 | Controlled by `flags`; present when this bit is set. |
| entities | 2 | Controlled by `flags`; present when this bit is set. |
| media | 3 | Controlled by `flags`; present when this bit is set. |
| reply_markup | 4 | Controlled by `flags`; present when this bit is set. |
| reply_to | 6 | Controlled by `flags`; present when this bit is set. |
| rich_message | 8 | Controlled by `flags`; present when this bit is set. |
| chat_instance | 10 | Controlled by `flags`; present when this bit is set. |
| anchor_msg_id | 11 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import EphemeralMessage
```

Public access: `miniproto.raw.types.EphemeralMessage`.

## Result family

[`EphemeralMessage`](/reference/telegram/types/results/ephemeral-message/)

## Relationships

- Result family: [`EphemeralMessage`](/reference/telegram/types/results/ephemeral-message/)
- Accepted by: [`ephemeral.welcomeMessages`](/reference/telegram/types/ephemeral/welcome-messages/), [`updateEditEphemeralMessage`](/reference/telegram/types/base/update-edit-ephemeral-message/), [`updateEphemeralBotCallbackQuery`](/reference/telegram/types/base/update-ephemeral-bot-callback-query/), [`updateNewEphemeralMessage`](/reference/telegram/types/base/update-new-ephemeral-message/)

[Schema sources](/reference/telegram/#provenance)

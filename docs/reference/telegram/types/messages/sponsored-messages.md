---
title: "messages.sponsoredMessages"
description: "Telegram type messages.sponsoredMessages returning messages.SponsoredMessages."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.sponsoredMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9aa4ce9f"
---

## Signature

```tl
messages.sponsoredMessages#9aa4ce9f flags:# posts_between:flags.0?int start_delay:flags.1?int between_delay:flags.2?int first_after_posts:flags.3?int messages:Vector<SponsoredMessage> chats:Vector<Chat> users:Vector<User> = messages.SponsoredMessages;
```

## Result type

`messages.SponsoredMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| posts_between | flags.0?int | flags.0 | — |  |
| start_delay | flags.1?int | flags.1 | — |  |
| between_delay | flags.2?int | flags.2 | — |  |
| first_after_posts | flags.3?int | flags.3 | — |  |
| messages | Vector<SponsoredMessage> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| posts_between | 0 | Controlled by `flags`; present when this bit is set. |
| start_delay | 1 | Controlled by `flags`; present when this bit is set. |
| between_delay | 2 | Controlled by `flags`; present when this bit is set. |
| first_after_posts | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesSponsoredMessages
```

Public access: `miniproto.raw.types.MessagesSponsoredMessages`.

## Result family

[`messages.SponsoredMessages`](/reference/telegram/types/results/messages-sponsored-messages/)

## Relationships

- Result family: [`messages.SponsoredMessages`](/reference/telegram/types/results/messages-sponsored-messages/)
- Related constructors: [`messages.sponsoredMessagesEmpty`](/reference/telegram/types/messages/sponsored-messages-empty/)
- Returned by: [`feed.getSponsoredMessages()`](/reference/telegram/functions/feed/get-sponsored-messages/), [`messages.getSponsoredMessages()`](/reference/telegram/functions/messages/get-sponsored-messages/)

[Schema sources](/reference/telegram/#provenance)

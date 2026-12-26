---
title: "chatInvite"
description: "Telegram type chatInvite returning ChatInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5c9d3702"
---

## Signature

```tl
chatInvite#5c9d3702 flags:# channel:flags.0?true broadcast:flags.1?true public:flags.2?true megagroup:flags.3?true request_needed:flags.6?true verified:flags.7?true scam:flags.8?true fake:flags.9?true can_refulfill_subscription:flags.11?true title:string about:flags.5?string photo:Photo participants_count:int participants:flags.4?Vector<User> color:int subscription_pricing:flags.10?StarsSubscriptionPricing subscription_form_id:flags.12?long bot_verification:flags.13?BotVerification = ChatInvite;
```

## Result type

`ChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| channel | flags.0?true | flags.0 | — |  |
| broadcast | flags.1?true | flags.1 | — |  |
| public | flags.2?true | flags.2 | — |  |
| megagroup | flags.3?true | flags.3 | — |  |
| request_needed | flags.6?true | flags.6 | — |  |
| verified | flags.7?true | flags.7 | — |  |
| scam | flags.8?true | flags.8 | — |  |
| fake | flags.9?true | flags.9 | — |  |
| can_refulfill_subscription | flags.11?true | flags.11 | — |  |
| title | string | — | — |  |
| about | flags.5?string | flags.5 | — |  |
| photo | Photo | — | — |  |
| participants_count | int | — | — |  |
| participants | flags.4?Vector<User> | flags.4 | — |  |
| color | int | — | — |  |
| subscription_pricing | flags.10?StarsSubscriptionPricing | flags.10 | — |  |
| subscription_form_id | flags.12?long | flags.12 | — |  |
| bot_verification | flags.13?BotVerification | flags.13 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| channel | 0 | Controlled by `flags`; present when this bit is set. |
| broadcast | 1 | Controlled by `flags`; present when this bit is set. |
| public | 2 | Controlled by `flags`; present when this bit is set. |
| megagroup | 3 | Controlled by `flags`; present when this bit is set. |
| request_needed | 6 | Controlled by `flags`; present when this bit is set. |
| verified | 7 | Controlled by `flags`; present when this bit is set. |
| scam | 8 | Controlled by `flags`; present when this bit is set. |
| fake | 9 | Controlled by `flags`; present when this bit is set. |
| can_refulfill_subscription | 11 | Controlled by `flags`; present when this bit is set. |
| about | 5 | Controlled by `flags`; present when this bit is set. |
| participants | 4 | Controlled by `flags`; present when this bit is set. |
| subscription_pricing | 10 | Controlled by `flags`; present when this bit is set. |
| subscription_form_id | 12 | Controlled by `flags`; present when this bit is set. |
| bot_verification | 13 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatInvite
```

Public access: `miniproto.raw.types.ChatInvite`.

## Result family

[`ChatInvite`](/reference/telegram/types/results/chat-invite/)

## Relationships

- Result family: [`ChatInvite`](/reference/telegram/types/results/chat-invite/)
- Related constructors: [`chatInviteAlready`](/reference/telegram/types/base/chat-invite-already/), [`chatInvitePeek`](/reference/telegram/types/base/chat-invite-peek/)
- Accepted by: [`recentMeUrlChatInvite`](/reference/telegram/types/base/recent-me-url-chat-invite/)
- Returned by: [`messages.checkChatInvite()`](/reference/telegram/functions/messages/check-chat-invite/)

[Schema sources](/reference/telegram/#provenance)

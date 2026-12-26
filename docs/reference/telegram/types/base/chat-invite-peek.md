---
title: "chatInvitePeek"
description: "Telegram type chatInvitePeek returning ChatInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatInvitePeek"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x61695cb0"
---

## Signature

```tl
chatInvitePeek#61695cb0 chat:Chat expires:int = ChatInvite;
```

## Result type

`ChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chat | Chat | — | — |  |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatInvitePeek
```

Public access: `miniproto.raw.types.ChatInvitePeek`.

## Result family

[`ChatInvite`](/reference/telegram/types/results/chat-invite/)

## Relationships

- Result family: [`ChatInvite`](/reference/telegram/types/results/chat-invite/)
- Related constructors: [`chatInvite`](/reference/telegram/types/base/chat-invite/), [`chatInviteAlready`](/reference/telegram/types/base/chat-invite-already/)
- Accepted by: [`recentMeUrlChatInvite`](/reference/telegram/types/base/recent-me-url-chat-invite/)
- Returned by: [`messages.checkChatInvite()`](/reference/telegram/functions/messages/check-chat-invite/)

[Schema sources](/reference/telegram/#provenance)

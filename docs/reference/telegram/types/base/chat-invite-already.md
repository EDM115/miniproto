---
title: "chatInviteAlready"
description: "Telegram type chatInviteAlready returning ChatInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatInviteAlready"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5a686d7c"
---

## Signature

```tl
chatInviteAlready#5a686d7c chat:Chat = ChatInvite;
```

## Result type

`ChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chat | Chat | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatInviteAlready
```

Public access: `miniproto.raw.types.ChatInviteAlready`.

## Result family

[`ChatInvite`](/reference/telegram/types/results/chat-invite/)

## Relationships

- Result family: [`ChatInvite`](/reference/telegram/types/results/chat-invite/)
- Related constructors: [`chatInvite`](/reference/telegram/types/base/chat-invite/), [`chatInvitePeek`](/reference/telegram/types/base/chat-invite-peek/)
- Accepted by: [`recentMeUrlChatInvite`](/reference/telegram/types/base/recent-me-url-chat-invite/)
- Returned by: [`messages.checkChatInvite()`](/reference/telegram/functions/messages/check-chat-invite/)

[Schema sources](/reference/telegram/#provenance)

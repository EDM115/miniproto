---
title: "messages.chatAdminsWithInvites"
description: "Telegram type messages.chatAdminsWithInvites returning messages.ChatAdminsWithInvites."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.chatAdminsWithInvites"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb69b72d7"
---

## Signature

```tl
messages.chatAdminsWithInvites#b69b72d7 admins:Vector<ChatAdminWithInvites> users:Vector<User> = messages.ChatAdminsWithInvites;
```

## Result type

`messages.ChatAdminsWithInvites`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| admins | Vector<ChatAdminWithInvites> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesChatAdminsWithInvites
```

Public access: `miniproto.raw.types.MessagesChatAdminsWithInvites`.

## Result family

[`messages.ChatAdminsWithInvites`](/reference/telegram/types/results/messages-chat-admins-with-invites/)

## Relationships

- Result family: [`messages.ChatAdminsWithInvites`](/reference/telegram/types/results/messages-chat-admins-with-invites/)
- Returned by: [`messages.getAdminsWithInvites()`](/reference/telegram/functions/messages/get-admins-with-invites/)

[Schema sources](/reference/telegram/#provenance)

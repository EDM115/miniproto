---
title: "chatAdminWithInvites"
description: "Telegram type chatAdminWithInvites returning ChatAdminWithInvites."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatAdminWithInvites"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xf2ecef23"
---

## Signature

```tl
chatAdminWithInvites#f2ecef23 admin_id:long invites_count:int revoked_invites_count:int = ChatAdminWithInvites;
```

## Result type

`ChatAdminWithInvites`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| admin_id | long | — | — |  |
| invites_count | int | — | — |  |
| revoked_invites_count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatAdminWithInvites
```

Public access: `miniproto.raw.types.ChatAdminWithInvites`.

## Result family

[`ChatAdminWithInvites`](/reference/telegram/types/results/chat-admin-with-invites/)

## Relationships

- Result family: [`ChatAdminWithInvites`](/reference/telegram/types/results/chat-admin-with-invites/)
- Accepted by: [`messages.chatAdminsWithInvites`](/reference/telegram/types/messages/chat-admins-with-invites/)

[Schema sources](/reference/telegram/#provenance)

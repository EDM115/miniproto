---
title: "messages.invitedUsers"
description: "Telegram type messages.invitedUsers returning messages.InvitedUsers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.invitedUsers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7f5defa6"
---

## Signature

```tl
messages.invitedUsers#7f5defa6 updates:Updates missing_invitees:Vector<MissingInvitee> = messages.InvitedUsers;
```

## Result type

`messages.InvitedUsers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| updates | Updates | — | — |  |
| missing_invitees | Vector<MissingInvitee> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesInvitedUsers
```

Public access: `miniproto.raw.types.MessagesInvitedUsers`.

## Result family

[`messages.InvitedUsers`](/reference/telegram/types/results/messages-invited-users/)

## Relationships

- Result family: [`messages.InvitedUsers`](/reference/telegram/types/results/messages-invited-users/)
- Returned by: [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/)

[Schema sources](/reference/telegram/#provenance)

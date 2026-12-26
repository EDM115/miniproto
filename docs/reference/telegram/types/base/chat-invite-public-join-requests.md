---
title: "chatInvitePublicJoinRequests"
description: "Telegram type chatInvitePublicJoinRequests returning ExportedChatInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatInvitePublicJoinRequests"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xed107ab7"
---

## Signature

```tl
chatInvitePublicJoinRequests#ed107ab7 = ExportedChatInvite;
```

## Result type

`ExportedChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import ChatInvitePublicJoinRequests
```

Public access: `miniproto.raw.types.ChatInvitePublicJoinRequests`.

## Result family

[`ExportedChatInvite`](/reference/telegram/types/results/exported-chat-invite/)

## Relationships

- Result family: [`ExportedChatInvite`](/reference/telegram/types/results/exported-chat-invite/)
- Related constructors: [`chatInviteExported`](/reference/telegram/types/base/chat-invite-exported/)
- Accepted by: [`channelAdminLogEventActionExportedInviteDelete`](/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-delete/), [`channelAdminLogEventActionExportedInviteEdit`](/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-edit/), [`channelAdminLogEventActionExportedInviteRevoke`](/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-revoke/), [`channelAdminLogEventActionParticipantJoinByInvite`](/reference/telegram/types/base/channel-admin-log-event-action-participant-join-by-invite/), [`channelAdminLogEventActionParticipantJoinByRequest`](/reference/telegram/types/base/channel-admin-log-event-action-participant-join-by-request/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatFull`](/reference/telegram/types/base/chat-full/), [`messages.exportedChatInvite`](/reference/telegram/types/messages/exported-chat-invite/), [`messages.exportedChatInviteReplaced`](/reference/telegram/types/messages/exported-chat-invite-replaced/), [`messages.exportedChatInvites`](/reference/telegram/types/messages/exported-chat-invites/), [`updateBotChatInviteRequester`](/reference/telegram/types/base/update-bot-chat-invite-requester/), [`updateChannelParticipant`](/reference/telegram/types/base/update-channel-participant/), [`updateChatParticipant`](/reference/telegram/types/base/update-chat-participant/)
- Returned by: [`messages.exportChatInvite()`](/reference/telegram/functions/messages/export-chat-invite/)

[Schema sources](/reference/telegram/#provenance)

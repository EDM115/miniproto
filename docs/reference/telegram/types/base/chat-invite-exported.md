---
title: "chatInviteExported"
description: "Telegram type chatInviteExported returning ExportedChatInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatInviteExported"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa22cbd96"
---

## Signature

```tl
chatInviteExported#a22cbd96 flags:# revoked:flags.0?true permanent:flags.5?true request_needed:flags.6?true link:string admin_id:long date:int start_date:flags.4?int expire_date:flags.1?int usage_limit:flags.2?int usage:flags.3?int requested:flags.7?int subscription_expired:flags.10?int title:flags.8?string subscription_pricing:flags.9?StarsSubscriptionPricing = ExportedChatInvite;
```

## Result type

`ExportedChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| revoked | flags.0?true | flags.0 | — |  |
| permanent | flags.5?true | flags.5 | — |  |
| request_needed | flags.6?true | flags.6 | — |  |
| link | string | — | — |  |
| admin_id | long | — | — |  |
| date | int | — | — |  |
| start_date | flags.4?int | flags.4 | — |  |
| expire_date | flags.1?int | flags.1 | — |  |
| usage_limit | flags.2?int | flags.2 | — |  |
| usage | flags.3?int | flags.3 | — |  |
| requested | flags.7?int | flags.7 | — |  |
| subscription_expired | flags.10?int | flags.10 | — |  |
| title | flags.8?string | flags.8 | — |  |
| subscription_pricing | flags.9?StarsSubscriptionPricing | flags.9 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| revoked | 0 | Controlled by `flags`; present when this bit is set. |
| permanent | 5 | Controlled by `flags`; present when this bit is set. |
| request_needed | 6 | Controlled by `flags`; present when this bit is set. |
| start_date | 4 | Controlled by `flags`; present when this bit is set. |
| expire_date | 1 | Controlled by `flags`; present when this bit is set. |
| usage_limit | 2 | Controlled by `flags`; present when this bit is set. |
| usage | 3 | Controlled by `flags`; present when this bit is set. |
| requested | 7 | Controlled by `flags`; present when this bit is set. |
| subscription_expired | 10 | Controlled by `flags`; present when this bit is set. |
| title | 8 | Controlled by `flags`; present when this bit is set. |
| subscription_pricing | 9 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatInviteExported
```

Public access: `miniproto.raw.types.ChatInviteExported`.

## Result family

[`ExportedChatInvite`](/reference/telegram/types/results/exported-chat-invite/)

## Relationships

- Result family: [`ExportedChatInvite`](/reference/telegram/types/results/exported-chat-invite/)
- Related constructors: [`chatInvitePublicJoinRequests`](/reference/telegram/types/base/chat-invite-public-join-requests/)
- Accepted by: [`channelAdminLogEventActionExportedInviteDelete`](/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-delete/), [`channelAdminLogEventActionExportedInviteEdit`](/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-edit/), [`channelAdminLogEventActionExportedInviteRevoke`](/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-revoke/), [`channelAdminLogEventActionParticipantJoinByInvite`](/reference/telegram/types/base/channel-admin-log-event-action-participant-join-by-invite/), [`channelAdminLogEventActionParticipantJoinByRequest`](/reference/telegram/types/base/channel-admin-log-event-action-participant-join-by-request/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatFull`](/reference/telegram/types/base/chat-full/), [`messages.exportedChatInvite`](/reference/telegram/types/messages/exported-chat-invite/), [`messages.exportedChatInviteReplaced`](/reference/telegram/types/messages/exported-chat-invite-replaced/), [`messages.exportedChatInvites`](/reference/telegram/types/messages/exported-chat-invites/), [`updateBotChatInviteRequester`](/reference/telegram/types/base/update-bot-chat-invite-requester/), [`updateChannelParticipant`](/reference/telegram/types/base/update-channel-participant/), [`updateChatParticipant`](/reference/telegram/types/base/update-chat-participant/)
- Returned by: [`messages.exportChatInvite()`](/reference/telegram/functions/messages/export-chat-invite/)

[Schema sources](/reference/telegram/#provenance)

# chatInviteExported

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-exported/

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

[`ExportedChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-chat-invite.md)

## Relationships

- Result family: [`ExportedChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-chat-invite.md)
- Related constructors: [`chatInvitePublicJoinRequests`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-public-join-requests.md)
- Accepted by: [`channelAdminLogEventActionExportedInviteDelete`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-delete.md), [`channelAdminLogEventActionExportedInviteEdit`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-edit.md), [`channelAdminLogEventActionExportedInviteRevoke`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-exported-invite-revoke.md), [`channelAdminLogEventActionParticipantJoinByInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-join-by-invite.md), [`channelAdminLogEventActionParticipantJoinByRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-join-by-request.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-full.md), [`messages.exportedChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invite.md), [`messages.exportedChatInviteReplaced`](https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invite-replaced.md), [`messages.exportedChatInvites`](https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invites.md), [`updateBotChatInviteRequester`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-chat-invite-requester.md), [`updateChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-participant.md), [`updateChatParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-chat-participant.md)
- Returned by: [`messages.exportChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/export-chat-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

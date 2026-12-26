# inputGroupCall

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call/

## Signature

```tl
inputGroupCall#d8aa840f id:long access_hash:long = InputGroupCall;
```

## Result type

`InputGroupCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputGroupCall
```

Public access: `miniproto.raw.types.InputGroupCall`.

## Result family

[`InputGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-group-call.md)

## Relationships

- Result family: [`InputGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-group-call.md)
- Related constructors: [`inputGroupCallInviteMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-invite-message.md), [`inputGroupCallSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-slug.md)
- Accepted by: [`phone.checkGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/check-group-call.md), [`phone.deleteConferenceCallParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-conference-call-participants.md), [`phone.deleteGroupCallMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-group-call-messages.md), [`phone.deleteGroupCallParticipantMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-group-call-participant-messages.md), [`phone.discardGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/discard-group-call.md), [`phone.editGroupCallParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/edit-group-call-participant.md), [`phone.editGroupCallTitle()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/edit-group-call-title.md), [`phone.exportGroupCallInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/export-group-call-invite.md), [`phone.getGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call.md), [`phone.getGroupCallChainBlocks()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-chain-blocks.md), [`phone.getGroupCallStars()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-stars.md), [`phone.getGroupCallStreamChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-stream-channels.md), [`phone.getGroupParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-participants.md), [`phone.inviteConferenceCallParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/invite-conference-call-participant.md), [`phone.inviteToGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/invite-to-group-call.md), [`phone.joinGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call.md), [`phone.joinGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call-presentation.md), [`phone.leaveGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/leave-group-call.md), [`phone.leaveGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/leave-group-call-presentation.md), [`phone.saveDefaultSendAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-default-send-as.md), [`phone.sendConferenceCallBroadcast()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-conference-call-broadcast.md), [`phone.sendGroupCallEncryptedMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-group-call-encrypted-message.md), [`phone.sendGroupCallMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-group-call-message.md), [`phone.startScheduledGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/start-scheduled-group-call.md), [`phone.toggleGroupCallRecord()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-record.md), [`phone.toggleGroupCallSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-settings.md), [`phone.toggleGroupCallStartSubscription()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-start-subscription.md), [`channelAdminLogEventActionDiscardGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-discard-group-call.md), [`channelAdminLogEventActionStartGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-start-group-call.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-full.md), [`inputGroupCallStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-stream.md), [`messageActionGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-group-call.md), [`messageActionGroupCallScheduled`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-group-call-scheduled.md), [`messageActionInviteToGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-invite-to-group-call.md), [`messageMediaVideoStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-video-stream.md), [`updateDeleteGroupCallMessages`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-delete-group-call-messages.md), [`updateGroupCallChainBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-group-call-chain-blocks.md), [`updateGroupCallEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-group-call-encrypted-message.md), [`updateGroupCallMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-group-call-message.md), [`updateGroupCallParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-group-call-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

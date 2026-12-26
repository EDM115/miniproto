# Telegram functions: phone

Source: https://edm115.github.io/miniproto/reference/telegram/functions/phone/

## Declarations

- [`phone.acceptCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/accept-call.md): `phone.PhoneCall`
- [`phone.checkGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/check-group-call.md): `Vector<int>`
- [`phone.confirmCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/confirm-call.md): `phone.PhoneCall`
- [`phone.createConferenceCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/create-conference-call.md): `Updates`
- [`phone.createGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/create-group-call.md): `Updates`
- [`phone.declineConferenceCallInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/decline-conference-call-invite.md): `Updates`
- [`phone.deleteConferenceCallParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-conference-call-participants.md): `Updates`
- [`phone.deleteGroupCallMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-group-call-messages.md): `Updates`
- [`phone.deleteGroupCallParticipantMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-group-call-participant-messages.md): `Updates`
- [`phone.discardCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/discard-call.md): `Updates`
- [`phone.discardGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/discard-group-call.md): `Updates`
- [`phone.editGroupCallParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/edit-group-call-participant.md): `Updates`
- [`phone.editGroupCallTitle()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/edit-group-call-title.md): `Updates`
- [`phone.exportGroupCallInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/export-group-call-invite.md): `phone.ExportedGroupCallInvite`
- [`phone.getCallConfig()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-call-config.md): `DataJSON`
- [`phone.getGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call.md): `phone.GroupCall`
- [`phone.getGroupCallChainBlocks()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-chain-blocks.md): `Updates`
- [`phone.getGroupCallJoinAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-join-as.md): `phone.JoinAsPeers`
- [`phone.getGroupCallStars()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-stars.md): `phone.GroupCallStars`
- [`phone.getGroupCallStreamChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-stream-channels.md): `phone.GroupCallStreamChannels`
- [`phone.getGroupCallStreamRtmpUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-stream-rtmp-url.md): `phone.GroupCallStreamRtmpUrl`
- [`phone.getGroupParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-participants.md): `phone.GroupParticipants`
- [`phone.inviteConferenceCallParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/invite-conference-call-participant.md): `Updates`
- [`phone.inviteToGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/invite-to-group-call.md): `Updates`
- [`phone.joinGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call.md): `Updates`
- [`phone.joinGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call-presentation.md): `Updates`
- [`phone.leaveGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/leave-group-call.md): `Updates`
- [`phone.leaveGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/leave-group-call-presentation.md): `Updates`
- [`phone.receivedCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/received-call.md): `Bool`
- [`phone.requestCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/request-call.md): `phone.PhoneCall`
- [`phone.saveCallDebug()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-debug.md): `Bool`
- [`phone.saveCallLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-log.md): `Bool`
- [`phone.saveDefaultGroupCallJoinAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-default-group-call-join-as.md): `Bool`
- [`phone.saveDefaultSendAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-default-send-as.md): `Bool`
- [`phone.sendConferenceCallBroadcast()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-conference-call-broadcast.md): `Updates`
- [`phone.sendGroupCallEncryptedMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-group-call-encrypted-message.md): `Bool`
- [`phone.sendGroupCallMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-group-call-message.md): `Updates`
- [`phone.sendSignalingData()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-signaling-data.md): `Bool`
- [`phone.setCallRating()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/set-call-rating.md): `Updates`
- [`phone.startScheduledGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/start-scheduled-group-call.md): `Updates`
- [`phone.toggleGroupCallRecord()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-record.md): `Updates`
- [`phone.toggleGroupCallSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-settings.md): `Updates`
- [`phone.toggleGroupCallStartSubscription()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-start-subscription.md): `Updates`

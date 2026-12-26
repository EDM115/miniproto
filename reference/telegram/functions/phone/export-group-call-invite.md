# phone.exportGroupCallInvite()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/phone/export-group-call-invite/

## Signature

```tl
phone.exportGroupCallInvite#e6aa647f flags:# can_self_unmute:flags.0?true call:InputGroupCall = phone.ExportedGroupCallInvite;
```

## Result type

`phone.ExportedGroupCallInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_self_unmute | flags.0?true | flags.0 | — |  |
| call | InputGroupCall | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_self_unmute | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PhoneExportGroupCallInvite
```

Public access: `miniproto.raw.functions.PhoneExportGroupCallInvite`.

## Result family

[`phone.ExportedGroupCallInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-exported-group-call-invite.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`GROUPCALL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/groupcall-invalid.md) | The specified group call is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`PUBLIC_CHANNEL_MISSING`](https://edm115.github.io/miniproto/reference/telegram/errors/public-channel-missing.md) | You can only export group call invite links for public chats or channels. |

## Accepted types

[`InputGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-group-call.md)
Known selected constructors: [`inputGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call.md), [`inputGroupCallInviteMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-invite-message.md), [`inputGroupCallSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-slug.md)

## Returned types

[`phone.ExportedGroupCallInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-exported-group-call-invite.md)
Known selected constructors: [`phone.exportedGroupCallInvite`](https://edm115.github.io/miniproto/reference/telegram/types/phone/exported-group-call-invite.md)

## Related methods

[`phone.checkGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/check-group-call.md), [`phone.deleteConferenceCallParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-conference-call-participants.md), [`phone.deleteGroupCallMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-group-call-messages.md), [`phone.deleteGroupCallParticipantMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/delete-group-call-participant-messages.md), [`phone.discardGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/discard-group-call.md), [`phone.editGroupCallParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/edit-group-call-participant.md), [`phone.editGroupCallTitle()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/edit-group-call-title.md), [`phone.getGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call.md), [`phone.getGroupCallChainBlocks()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-chain-blocks.md), [`phone.getGroupCallStars()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-stars.md), [`phone.getGroupCallStreamChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-stream-channels.md), [`phone.getGroupParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-participants.md), [`phone.inviteConferenceCallParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/invite-conference-call-participant.md), [`phone.inviteToGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/invite-to-group-call.md), [`phone.joinGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call.md), [`phone.joinGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call-presentation.md), [`phone.leaveGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/leave-group-call.md), [`phone.leaveGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/leave-group-call-presentation.md), [`phone.saveDefaultSendAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-default-send-as.md), [`phone.sendConferenceCallBroadcast()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-conference-call-broadcast.md), [`phone.sendGroupCallEncryptedMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-group-call-encrypted-message.md), [`phone.sendGroupCallMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-group-call-message.md), [`phone.startScheduledGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/start-scheduled-group-call.md), [`phone.toggleGroupCallRecord()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-record.md), [`phone.toggleGroupCallSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-settings.md), [`phone.toggleGroupCallStartSubscription()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-start-subscription.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

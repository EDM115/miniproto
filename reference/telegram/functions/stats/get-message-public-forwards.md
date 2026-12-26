# stats.getMessagePublicForwards()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-message-public-forwards/

## Signature

```tl
stats.getMessagePublicForwards#5f150144 channel:InputChannel msg_id:int offset:string limit:int = stats.PublicForwards;
```

## Result type

`stats.PublicForwards`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| channel | InputChannel | — | — |  |
| msg_id | int | — | — |  |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import StatsGetMessagePublicForwards
```

Public access: `miniproto.raw.functions.StatsGetMessagePublicForwards`.

## Result family

[`stats.PublicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-public-forwards.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHANNEL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-invalid.md) | The provided channel is invalid. |
| 400 | [`CHAT_ADMIN_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-admin-required.md) | You must be an admin in this chat to do this. |
| 400 | [`MESSAGE_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/message-id-invalid.md) | The provided message id is invalid. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputChannel`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-channel.md)
Known selected constructors: [`inputChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-channel.md), [`inputChannelEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-channel-empty.md), [`inputChannelFromMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-channel-from-message.md)

## Returned types

[`stats.PublicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-public-forwards.md)
Known selected constructors: [`stats.publicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/stats/public-forwards.md)

## Related methods

[`account.updatePersonalChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-personal-channel.md), [`channels.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/check-username.md), [`channels.convertToGigagroup()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/convert-to-gigagroup.md), [`channels.deactivateAllUsernames()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/deactivate-all-usernames.md), [`channels.deleteChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-channel.md), [`channels.deleteHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-history.md), [`channels.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-messages.md), [`channels.deleteParticipantHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-participant-history.md), [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), [`channels.editBanned()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-banned.md), [`channels.editChannelNews()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-channel-news.md), [`channels.editLocation()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-location.md), [`channels.editPhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-photo.md), [`channels.editTitle()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-title.md), [`channels.exportMessageLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/export-message-link.md), [`channels.getAdminLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-admin-log.md), [`channels.getChannelRecommendations()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channel-recommendations.md), [`channels.getChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channels.md), [`channels.getFullChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-full-channel.md), [`channels.getMessageAuthor()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-message-author.md), [`channels.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-messages.md), [`channels.getParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participant.md), [`channels.getParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participants.md), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`channels.leaveChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/leave-channel.md), [`channels.readHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/read-history.md), [`channels.readMessageContents()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/read-message-contents.md), [`channels.reorderUsernames()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/reorder-usernames.md), [`channels.reportAntiSpamFalsePositive()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/report-anti-spam-false-positive.md), [`channels.reportSpam()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/report-spam.md), [`channels.restrictSponsoredMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/restrict-sponsored-messages.md), [`channels.setBoostsToUnblockRestrictions()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-boosts-to-unblock-restrictions.md), [`channels.setDiscussionGroup()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-discussion-group.md), [`channels.setEmojiStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-emoji-stickers.md), [`channels.setMainProfileTab()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-main-profile-tab.md), [`channels.setStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-stickers.md), [`channels.toggleAntiSpam()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-anti-spam.md), [`channels.toggleAutotranslation()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-autotranslation.md), [`channels.toggleForum()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-forum.md), [`channels.toggleJoinRequest()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-join-request.md), [`channels.toggleJoinToSend()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-join-to-send.md), [`channels.toggleParticipantsHidden()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-participants-hidden.md), [`channels.togglePreHistoryHidden()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-pre-history-hidden.md), [`channels.toggleSignatures()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-signatures.md), [`channels.toggleSlowMode()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-slow-mode.md), [`channels.toggleUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-username.md), [`channels.toggleViewForumAsMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-view-forum-as-messages.md), [`channels.updateColor()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-color.md), [`channels.updateEmojiStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-emoji-status.md), [`channels.updatePaidMessagesPrice()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-paid-messages-price.md), [`channels.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-username.md), [`communities.getParticipantJoinedChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/get-participant-joined-chats.md), [`communities.getPeerLinkRequests()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/get-peer-link-requests.md), [`communities.toggleAllPeerLinkRequestApproval()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/toggle-all-peer-link-request-approval.md), [`communities.toggleCommunityCollapsedInDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/toggle-community-collapsed-in-dialogs.md), [`communities.toggleParticipantBanned()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/toggle-participant-banned.md), [`communities.togglePeerLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/toggle-peer-link.md), [`communities.togglePeerLinkRequestApproval()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/toggle-peer-link-request-approval.md), [`feed.setChannelHidden()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/set-channel-hidden.md), [`messages.searchGlobal()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-global.md), [`stats.getBroadcastStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-broadcast-stats.md), [`stats.getMegagroupStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-megagroup-stats.md), [`stats.getMessageStats()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-message-stats.md), [`stats.getStoryPublicForwards()`](https://edm115.github.io/miniproto/reference/telegram/functions/stats/get-story-public-forwards.md), [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

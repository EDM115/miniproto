---
title: "communities.getPeerLinkRequests"
description: "Telegram function communities.getPeerLinkRequests() returning communities.PeerLinkRequests."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "communities.getPeerLinkRequests"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "communities"
layer: 238
schema_source: "tdlib"
constructor_id: "0x93773344"
---

## Signature

```tl
communities.getPeerLinkRequests#93773344 community:InputChannel offset:string limit:int = communities.PeerLinkRequests;
```

## Result type

`communities.PeerLinkRequests`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| community | InputChannel | — | — |  |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import CommunitiesGetPeerLinkRequests
```

Public access: `miniproto.raw.functions.CommunitiesGetPeerLinkRequests`.

## Result family

[`communities.PeerLinkRequests`](/reference/telegram/types/results/communities-peer-link-requests/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputChannel`](/reference/telegram/types/results/input-channel/)
Known selected constructors: [`inputChannel`](/reference/telegram/types/base/input-channel/), [`inputChannelEmpty`](/reference/telegram/types/base/input-channel-empty/), [`inputChannelFromMessage`](/reference/telegram/types/base/input-channel-from-message/)

## Returned types

[`communities.PeerLinkRequests`](/reference/telegram/types/results/communities-peer-link-requests/)
Known selected constructors: [`communities.peerLinkRequests`](/reference/telegram/types/communities/peer-link-requests/)

## Related methods

[`account.updatePersonalChannel()`](/reference/telegram/functions/account/update-personal-channel/), [`channels.checkUsername()`](/reference/telegram/functions/channels/check-username/), [`channels.convertToGigagroup()`](/reference/telegram/functions/channels/convert-to-gigagroup/), [`channels.deactivateAllUsernames()`](/reference/telegram/functions/channels/deactivate-all-usernames/), [`channels.deleteChannel()`](/reference/telegram/functions/channels/delete-channel/), [`channels.deleteHistory()`](/reference/telegram/functions/channels/delete-history/), [`channels.deleteMessages()`](/reference/telegram/functions/channels/delete-messages/), [`channels.deleteParticipantHistory()`](/reference/telegram/functions/channels/delete-participant-history/), [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.editBanned()`](/reference/telegram/functions/channels/edit-banned/), [`channels.editChannelNews()`](/reference/telegram/functions/channels/edit-channel-news/), [`channels.editLocation()`](/reference/telegram/functions/channels/edit-location/), [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`channels.editTitle()`](/reference/telegram/functions/channels/edit-title/), [`channels.exportMessageLink()`](/reference/telegram/functions/channels/export-message-link/), [`channels.getAdminLog()`](/reference/telegram/functions/channels/get-admin-log/), [`channels.getChannelRecommendations()`](/reference/telegram/functions/channels/get-channel-recommendations/), [`channels.getChannels()`](/reference/telegram/functions/channels/get-channels/), [`channels.getFullChannel()`](/reference/telegram/functions/channels/get-full-channel/), [`channels.getMessageAuthor()`](/reference/telegram/functions/channels/get-message-author/), [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`channels.getParticipant()`](/reference/telegram/functions/channels/get-participant/), [`channels.getParticipants()`](/reference/telegram/functions/channels/get-participants/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`channels.leaveChannel()`](/reference/telegram/functions/channels/leave-channel/), [`channels.readHistory()`](/reference/telegram/functions/channels/read-history/), [`channels.readMessageContents()`](/reference/telegram/functions/channels/read-message-contents/), [`channels.reorderUsernames()`](/reference/telegram/functions/channels/reorder-usernames/), [`channels.reportAntiSpamFalsePositive()`](/reference/telegram/functions/channels/report-anti-spam-false-positive/), [`channels.reportSpam()`](/reference/telegram/functions/channels/report-spam/), [`channels.restrictSponsoredMessages()`](/reference/telegram/functions/channels/restrict-sponsored-messages/), [`channels.setBoostsToUnblockRestrictions()`](/reference/telegram/functions/channels/set-boosts-to-unblock-restrictions/), [`channels.setDiscussionGroup()`](/reference/telegram/functions/channels/set-discussion-group/), [`channels.setEmojiStickers()`](/reference/telegram/functions/channels/set-emoji-stickers/), [`channels.setMainProfileTab()`](/reference/telegram/functions/channels/set-main-profile-tab/), [`channels.setStickers()`](/reference/telegram/functions/channels/set-stickers/), [`channels.toggleAntiSpam()`](/reference/telegram/functions/channels/toggle-anti-spam/), [`channels.toggleAutotranslation()`](/reference/telegram/functions/channels/toggle-autotranslation/), [`channels.toggleForum()`](/reference/telegram/functions/channels/toggle-forum/), [`channels.toggleJoinRequest()`](/reference/telegram/functions/channels/toggle-join-request/), [`channels.toggleJoinToSend()`](/reference/telegram/functions/channels/toggle-join-to-send/), [`channels.toggleParticipantsHidden()`](/reference/telegram/functions/channels/toggle-participants-hidden/), [`channels.togglePreHistoryHidden()`](/reference/telegram/functions/channels/toggle-pre-history-hidden/), [`channels.toggleSignatures()`](/reference/telegram/functions/channels/toggle-signatures/), [`channels.toggleSlowMode()`](/reference/telegram/functions/channels/toggle-slow-mode/), [`channels.toggleUsername()`](/reference/telegram/functions/channels/toggle-username/), [`channels.toggleViewForumAsMessages()`](/reference/telegram/functions/channels/toggle-view-forum-as-messages/), [`channels.updateColor()`](/reference/telegram/functions/channels/update-color/), [`channels.updateEmojiStatus()`](/reference/telegram/functions/channels/update-emoji-status/), [`channels.updatePaidMessagesPrice()`](/reference/telegram/functions/channels/update-paid-messages-price/), [`channels.updateUsername()`](/reference/telegram/functions/channels/update-username/), [`communities.getParticipantJoinedChats()`](/reference/telegram/functions/communities/get-participant-joined-chats/), [`communities.toggleAllPeerLinkRequestApproval()`](/reference/telegram/functions/communities/toggle-all-peer-link-request-approval/), [`communities.toggleCommunityCollapsedInDialogs()`](/reference/telegram/functions/communities/toggle-community-collapsed-in-dialogs/), [`communities.toggleParticipantBanned()`](/reference/telegram/functions/communities/toggle-participant-banned/), [`communities.togglePeerLink()`](/reference/telegram/functions/communities/toggle-peer-link/), [`communities.togglePeerLinkRequestApproval()`](/reference/telegram/functions/communities/toggle-peer-link-request-approval/), [`feed.setChannelHidden()`](/reference/telegram/functions/feed/set-channel-hidden/), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/), [`stats.getBroadcastStats()`](/reference/telegram/functions/stats/get-broadcast-stats/), [`stats.getMegagroupStats()`](/reference/telegram/functions/stats/get-megagroup-stats/), [`stats.getMessagePublicForwards()`](/reference/telegram/functions/stats/get-message-public-forwards/), [`stats.getMessageStats()`](/reference/telegram/functions/stats/get-message-stats/), [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/)

[Schema sources](/reference/telegram/#provenance)

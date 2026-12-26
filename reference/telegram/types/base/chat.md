# chat

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat/

## Signature

```tl
chat#41cbf256 flags:# creator:flags.0?true left:flags.2?true deactivated:flags.5?true call_active:flags.23?true call_not_empty:flags.24?true noforwards:flags.25?true id:long title:string photo:ChatPhoto participants_count:int date:int version:int migrated_to:flags.6?InputChannel admin_rights:flags.14?ChatAdminRights default_banned_rights:flags.18?ChatBannedRights = Chat;
```

## Result type

`Chat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| creator | flags.0?true | flags.0 | — |  |
| left | flags.2?true | flags.2 | — |  |
| deactivated | flags.5?true | flags.5 | — |  |
| call_active | flags.23?true | flags.23 | — |  |
| call_not_empty | flags.24?true | flags.24 | — |  |
| noforwards | flags.25?true | flags.25 | — |  |
| id | long | — | — |  |
| title | string | — | — |  |
| photo | ChatPhoto | — | — |  |
| participants_count | int | — | — |  |
| date | int | — | — |  |
| version | int | — | — |  |
| migrated_to | flags.6?InputChannel | flags.6 | — |  |
| admin_rights | flags.14?ChatAdminRights | flags.14 | — |  |
| default_banned_rights | flags.18?ChatBannedRights | flags.18 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creator | 0 | Controlled by `flags`; present when this bit is set. |
| left | 2 | Controlled by `flags`; present when this bit is set. |
| deactivated | 5 | Controlled by `flags`; present when this bit is set. |
| call_active | 23 | Controlled by `flags`; present when this bit is set. |
| call_not_empty | 24 | Controlled by `flags`; present when this bit is set. |
| noforwards | 25 | Controlled by `flags`; present when this bit is set. |
| migrated_to | 6 | Controlled by `flags`; present when this bit is set. |
| admin_rights | 14 | Controlled by `flags`; present when this bit is set. |
| default_banned_rights | 18 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Chat
```

Public access: `miniproto.raw.types.Chat`.

## Result family

[`Chat`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat.md)

## Relationships

- Result family: [`Chat`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat.md)
- Related constructors: [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`channelForbidden`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-forbidden.md), [`chatEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-empty.md), [`chatForbidden`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-forbidden.md), [`community`](https://edm115.github.io/miniproto/reference/telegram/types/base/community.md), [`communityForbidden`](https://edm115.github.io/miniproto/reference/telegram/types/base/community-forbidden.md)
- Accepted by: [`account.autoSaveSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/auto-save-settings.md), [`account.businessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/business-chat-links.md), [`account.chatThemes`](https://edm115.github.io/miniproto/reference/telegram/types/account/chat-themes.md), [`account.privacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/account/privacy-rules.md), [`account.resolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/resolved-business-chat-links.md), [`channels.adminLogResults`](https://edm115.github.io/miniproto/reference/telegram/types/channels/admin-log-results.md), [`channels.channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participant.md), [`channels.channelParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participants.md), [`channels.sendAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/channels/send-as-peers.md), [`chatInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-already.md), [`chatInvitePeek`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-peek.md), [`chatlists.chatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite.md), [`chatlists.chatlistInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite-already.md), [`chatlists.chatlistUpdates`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-updates.md), [`chatlists.exportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-invites.md), [`communities.participantJoinedChats`](https://edm115.github.io/miniproto/reference/telegram/types/communities/participant-joined-chats.md), [`communities.peerLinkRequests`](https://edm115.github.io/miniproto/reference/telegram/types/communities/peer-link-requests.md), [`contacts.blocked`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked.md), [`contacts.blockedSlice`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked-slice.md), [`contacts.found`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/found.md), [`contacts.resolvedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/resolved-peer.md), [`contacts.sponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/sponsored-peers.md), [`contacts.topPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers.md), [`feed.feedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages.md), [`feed.forYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/feed/for-you-feed.md), [`feed.hiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/feed/hidden-channels.md), [`help.promoData`](https://edm115.github.io/miniproto/reference/telegram/types/help/promo-data.md), [`help.recentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/help/recent-me-urls.md), [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-full.md), [`messages.chats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats.md), [`messages.chatsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats-slice.md), [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.discussionMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/discussion-message.md), [`messages.forumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/messages/forum-topics.md), [`messages.inactiveChats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/inactive-chats.md), [`messages.messageReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/message-reactions-list.md), [`messages.messageViews`](https://edm115.github.io/miniproto/reference/telegram/types/messages/message-views.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`messages.peerSettings`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-settings.md), [`messages.quickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/messages/quick-replies.md), [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md), [`messages.searchResultsCalendar`](https://edm115.github.io/miniproto/reference/telegram/types/messages/search-results-calendar.md), [`messages.sponsoredMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sponsored-messages.md), [`messages.votesList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/votes-list.md), [`messages.webPage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page.md), [`messages.webPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview.md), [`pageBlockChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-channel.md), [`payments.checkedGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/payments/checked-gift-code.md), [`payments.resaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts.md), [`payments.savedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/saved-star-gifts.md), [`payments.starGiftActiveAuctions`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-active-auctions.md), [`payments.starGiftAuctionAcquiredGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-acquired-gifts.md), [`payments.starGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-state.md), [`payments.starGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gifts.md), [`payments.starsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-status.md), [`payments.uniqueStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/payments/unique-star-gift.md), [`phone.groupCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call.md), [`phone.groupCallStars`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call-stars.md), [`phone.groupParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-participants.md), [`phone.joinAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/phone/join-as-peers.md), [`premium.myBoosts`](https://edm115.github.io/miniproto/reference/telegram/types/premium/my-boosts.md), [`stats.publicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/stats/public-forwards.md), [`stories.allStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories.md), [`stories.foundStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/found-stories.md), [`stories.peerStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/peer-stories.md), [`stories.stories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/stories.md), [`stories.storyReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-reactions-list.md), [`stories.storyViewsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views-list.md), [`updates`](https://edm115.github.io/miniproto/reference/telegram/types/base/updates.md), [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md), [`updatesCombined`](https://edm115.github.io/miniproto/reference/telegram/types/base/updates-combined.md), [`users.userFull`](https://edm115.github.io/miniproto/reference/telegram/types/users/user-full.md), [`wallet.transactions`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/transactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

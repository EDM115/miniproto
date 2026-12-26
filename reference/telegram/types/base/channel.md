# channel

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel/

## Signature

```tl
channel#7ad15240 flags:# creator:flags.0?true left:flags.2?true broadcast:flags.5?true verified:flags.7?true megagroup:flags.8?true restricted:flags.9?true signatures:flags.11?true min:flags.12?true scam:flags.19?true has_link:flags.20?true has_geo:flags.21?true slowmode_enabled:flags.22?true call_active:flags.23?true call_not_empty:flags.24?true fake:flags.25?true gigagroup:flags.26?true noforwards:flags.27?true join_to_send:flags.28?true join_request:flags.29?true forum:flags.30?true flags2:# stories_hidden:flags2.1?true stories_hidden_min:flags2.2?true stories_unavailable:flags2.3?true signature_profiles:flags2.12?true autotranslation:flags2.15?true broadcast_messages_allowed:flags2.16?true monoforum:flags2.17?true forum_tabs:flags2.19?true in_news:flags2.21?true forum_sidebar:flags2.23?true id:long access_hash:flags.13?long title:string username:flags.6?string photo:ChatPhoto date:int restriction_reason:flags.9?Vector<RestrictionReason> admin_rights:flags.14?ChatAdminRights banned_rights:flags.15?ChatBannedRights default_banned_rights:flags.18?ChatBannedRights participants_count:flags.17?int usernames:flags2.0?Vector<Username> stories_max_id:flags2.4?RecentStory color:flags2.7?PeerColor profile_color:flags2.8?PeerColor emoji_status:flags2.9?EmojiStatus level:flags2.10?int subscription_until_date:flags2.11?int bot_verification_icon:flags2.13?long send_paid_messages_stars:flags2.14?long linked_monoforum_id:flags2.18?long linked_community_id:flags2.20?long pinned_msg_id:flags2.22?int = Chat;
```

## Result type

`Chat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| creator | flags.0?true | flags.0 | — |  |
| left | flags.2?true | flags.2 | — |  |
| broadcast | flags.5?true | flags.5 | — |  |
| verified | flags.7?true | flags.7 | — |  |
| megagroup | flags.8?true | flags.8 | — |  |
| restricted | flags.9?true | flags.9 | — |  |
| signatures | flags.11?true | flags.11 | — |  |
| min | flags.12?true | flags.12 | — |  |
| scam | flags.19?true | flags.19 | — |  |
| has_link | flags.20?true | flags.20 | — |  |
| has_geo | flags.21?true | flags.21 | — |  |
| slowmode_enabled | flags.22?true | flags.22 | — |  |
| call_active | flags.23?true | flags.23 | — |  |
| call_not_empty | flags.24?true | flags.24 | — |  |
| fake | flags.25?true | flags.25 | — |  |
| gigagroup | flags.26?true | flags.26 | — |  |
| noforwards | flags.27?true | flags.27 | — |  |
| join_to_send | flags.28?true | flags.28 | — |  |
| join_request | flags.29?true | flags.29 | — |  |
| forum | flags.30?true | flags.30 | — |  |
| flags2 | # | flag word | — |  |
| stories_hidden | flags2.1?true | flags2.1 | — |  |
| stories_hidden_min | flags2.2?true | flags2.2 | — |  |
| stories_unavailable | flags2.3?true | flags2.3 | — |  |
| signature_profiles | flags2.12?true | flags2.12 | — |  |
| autotranslation | flags2.15?true | flags2.15 | — |  |
| broadcast_messages_allowed | flags2.16?true | flags2.16 | — |  |
| monoforum | flags2.17?true | flags2.17 | — |  |
| forum_tabs | flags2.19?true | flags2.19 | — |  |
| in_news | flags2.21?true | flags2.21 | — |  |
| forum_sidebar | flags2.23?true | flags2.23 | — |  |
| id | long | — | — |  |
| access_hash | flags.13?long | flags.13 | — |  |
| title | string | — | — |  |
| username | flags.6?string | flags.6 | — |  |
| photo | ChatPhoto | — | — |  |
| date | int | — | — |  |
| restriction_reason | flags.9?Vector<RestrictionReason> | flags.9 | — |  |
| admin_rights | flags.14?ChatAdminRights | flags.14 | — |  |
| banned_rights | flags.15?ChatBannedRights | flags.15 | — |  |
| default_banned_rights | flags.18?ChatBannedRights | flags.18 | — |  |
| participants_count | flags.17?int | flags.17 | — |  |
| usernames | flags2.0?Vector<Username> | flags2.0 | — |  |
| stories_max_id | flags2.4?RecentStory | flags2.4 | — |  |
| color | flags2.7?PeerColor | flags2.7 | — |  |
| profile_color | flags2.8?PeerColor | flags2.8 | — |  |
| emoji_status | flags2.9?EmojiStatus | flags2.9 | — |  |
| level | flags2.10?int | flags2.10 | — |  |
| subscription_until_date | flags2.11?int | flags2.11 | — |  |
| bot_verification_icon | flags2.13?long | flags2.13 | — |  |
| send_paid_messages_stars | flags2.14?long | flags2.14 | — |  |
| linked_monoforum_id | flags2.18?long | flags2.18 | — |  |
| linked_community_id | flags2.20?long | flags2.20 | — |  |
| pinned_msg_id | flags2.22?int | flags2.22 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creator | 0 | Controlled by `flags`; present when this bit is set. |
| left | 2 | Controlled by `flags`; present when this bit is set. |
| broadcast | 5 | Controlled by `flags`; present when this bit is set. |
| verified | 7 | Controlled by `flags`; present when this bit is set. |
| megagroup | 8 | Controlled by `flags`; present when this bit is set. |
| restricted | 9 | Controlled by `flags`; present when this bit is set. |
| signatures | 11 | Controlled by `flags`; present when this bit is set. |
| min | 12 | Controlled by `flags`; present when this bit is set. |
| scam | 19 | Controlled by `flags`; present when this bit is set. |
| has_link | 20 | Controlled by `flags`; present when this bit is set. |
| has_geo | 21 | Controlled by `flags`; present when this bit is set. |
| slowmode_enabled | 22 | Controlled by `flags`; present when this bit is set. |
| call_active | 23 | Controlled by `flags`; present when this bit is set. |
| call_not_empty | 24 | Controlled by `flags`; present when this bit is set. |
| fake | 25 | Controlled by `flags`; present when this bit is set. |
| gigagroup | 26 | Controlled by `flags`; present when this bit is set. |
| noforwards | 27 | Controlled by `flags`; present when this bit is set. |
| join_to_send | 28 | Controlled by `flags`; present when this bit is set. |
| join_request | 29 | Controlled by `flags`; present when this bit is set. |
| forum | 30 | Controlled by `flags`; present when this bit is set. |
| stories_hidden | 1 | Controlled by `flags2`; present when this bit is set. |
| stories_hidden_min | 2 | Controlled by `flags2`; present when this bit is set. |
| stories_unavailable | 3 | Controlled by `flags2`; present when this bit is set. |
| signature_profiles | 12 | Controlled by `flags2`; present when this bit is set. |
| autotranslation | 15 | Controlled by `flags2`; present when this bit is set. |
| broadcast_messages_allowed | 16 | Controlled by `flags2`; present when this bit is set. |
| monoforum | 17 | Controlled by `flags2`; present when this bit is set. |
| forum_tabs | 19 | Controlled by `flags2`; present when this bit is set. |
| in_news | 21 | Controlled by `flags2`; present when this bit is set. |
| forum_sidebar | 23 | Controlled by `flags2`; present when this bit is set. |
| access_hash | 13 | Controlled by `flags`; present when this bit is set. |
| username | 6 | Controlled by `flags`; present when this bit is set. |
| restriction_reason | 9 | Controlled by `flags`; present when this bit is set. |
| admin_rights | 14 | Controlled by `flags`; present when this bit is set. |
| banned_rights | 15 | Controlled by `flags`; present when this bit is set. |
| default_banned_rights | 18 | Controlled by `flags`; present when this bit is set. |
| participants_count | 17 | Controlled by `flags`; present when this bit is set. |
| usernames | 0 | Controlled by `flags2`; present when this bit is set. |
| stories_max_id | 4 | Controlled by `flags2`; present when this bit is set. |
| color | 7 | Controlled by `flags2`; present when this bit is set. |
| profile_color | 8 | Controlled by `flags2`; present when this bit is set. |
| emoji_status | 9 | Controlled by `flags2`; present when this bit is set. |
| level | 10 | Controlled by `flags2`; present when this bit is set. |
| subscription_until_date | 11 | Controlled by `flags2`; present when this bit is set. |
| bot_verification_icon | 13 | Controlled by `flags2`; present when this bit is set. |
| send_paid_messages_stars | 14 | Controlled by `flags2`; present when this bit is set. |
| linked_monoforum_id | 18 | Controlled by `flags2`; present when this bit is set. |
| linked_community_id | 20 | Controlled by `flags2`; present when this bit is set. |
| pinned_msg_id | 22 | Controlled by `flags2`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Channel
```

Public access: `miniproto.raw.types.Channel`.

## Result family

[`Chat`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat.md)

## Relationships

- Result family: [`Chat`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat.md)
- Related constructors: [`channelForbidden`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-forbidden.md), [`chat`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat.md), [`chatEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-empty.md), [`chatForbidden`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-forbidden.md), [`community`](https://edm115.github.io/miniproto/reference/telegram/types/base/community.md), [`communityForbidden`](https://edm115.github.io/miniproto/reference/telegram/types/base/community-forbidden.md)
- Accepted by: [`account.autoSaveSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/auto-save-settings.md), [`account.businessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/business-chat-links.md), [`account.chatThemes`](https://edm115.github.io/miniproto/reference/telegram/types/account/chat-themes.md), [`account.privacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/account/privacy-rules.md), [`account.resolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/resolved-business-chat-links.md), [`channels.adminLogResults`](https://edm115.github.io/miniproto/reference/telegram/types/channels/admin-log-results.md), [`channels.channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participant.md), [`channels.channelParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participants.md), [`channels.sendAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/channels/send-as-peers.md), [`chatInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-already.md), [`chatInvitePeek`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-peek.md), [`chatlists.chatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite.md), [`chatlists.chatlistInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite-already.md), [`chatlists.chatlistUpdates`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-updates.md), [`chatlists.exportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-invites.md), [`communities.participantJoinedChats`](https://edm115.github.io/miniproto/reference/telegram/types/communities/participant-joined-chats.md), [`communities.peerLinkRequests`](https://edm115.github.io/miniproto/reference/telegram/types/communities/peer-link-requests.md), [`contacts.blocked`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked.md), [`contacts.blockedSlice`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked-slice.md), [`contacts.found`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/found.md), [`contacts.resolvedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/resolved-peer.md), [`contacts.sponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/sponsored-peers.md), [`contacts.topPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers.md), [`feed.feedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages.md), [`feed.forYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/feed/for-you-feed.md), [`feed.hiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/feed/hidden-channels.md), [`help.promoData`](https://edm115.github.io/miniproto/reference/telegram/types/help/promo-data.md), [`help.recentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/help/recent-me-urls.md), [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-full.md), [`messages.chats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats.md), [`messages.chatsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats-slice.md), [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.discussionMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/discussion-message.md), [`messages.forumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/messages/forum-topics.md), [`messages.inactiveChats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/inactive-chats.md), [`messages.messageReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/message-reactions-list.md), [`messages.messageViews`](https://edm115.github.io/miniproto/reference/telegram/types/messages/message-views.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`messages.peerSettings`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-settings.md), [`messages.quickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/messages/quick-replies.md), [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md), [`messages.searchResultsCalendar`](https://edm115.github.io/miniproto/reference/telegram/types/messages/search-results-calendar.md), [`messages.sponsoredMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sponsored-messages.md), [`messages.votesList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/votes-list.md), [`messages.webPage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page.md), [`messages.webPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview.md), [`pageBlockChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-channel.md), [`payments.checkedGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/payments/checked-gift-code.md), [`payments.resaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts.md), [`payments.savedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/saved-star-gifts.md), [`payments.starGiftActiveAuctions`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-active-auctions.md), [`payments.starGiftAuctionAcquiredGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-acquired-gifts.md), [`payments.starGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-state.md), [`payments.starGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gifts.md), [`payments.starsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-status.md), [`payments.uniqueStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/payments/unique-star-gift.md), [`phone.groupCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call.md), [`phone.groupCallStars`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call-stars.md), [`phone.groupParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-participants.md), [`phone.joinAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/phone/join-as-peers.md), [`premium.myBoosts`](https://edm115.github.io/miniproto/reference/telegram/types/premium/my-boosts.md), [`stats.publicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/stats/public-forwards.md), [`stories.allStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories.md), [`stories.foundStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/found-stories.md), [`stories.peerStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/peer-stories.md), [`stories.stories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/stories.md), [`stories.storyReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-reactions-list.md), [`stories.storyViewsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views-list.md), [`updates`](https://edm115.github.io/miniproto/reference/telegram/types/base/updates.md), [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md), [`updatesCombined`](https://edm115.github.io/miniproto/reference/telegram/types/base/updates-combined.md), [`users.userFull`](https://edm115.github.io/miniproto/reference/telegram/types/users/user-full.md), [`wallet.transactions`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/transactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

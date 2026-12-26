# user

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/user/

## Signature

```tl
user#b1b8cc83 flags:# self:flags.10?true contact:flags.11?true mutual_contact:flags.12?true deleted:flags.13?true bot:flags.14?true bot_chat_history:flags.15?true bot_nochats:flags.16?true verified:flags.17?true restricted:flags.18?true min:flags.20?true bot_inline_geo:flags.21?true support:flags.23?true scam:flags.24?true apply_min_photo:flags.25?true fake:flags.26?true bot_attach_menu:flags.27?true premium:flags.28?true attach_menu_enabled:flags.29?true flags2:# bot_can_edit:flags2.1?true close_friend:flags2.2?true stories_hidden:flags2.3?true stories_unavailable:flags2.4?true contact_require_premium:flags2.10?true bot_business:flags2.11?true bot_has_main_app:flags2.13?true bot_forum_view:flags2.16?true bot_forum_can_manage_topics:flags2.17?true bot_can_manage_bots:flags2.18?true bot_guestchat:flags2.19?true bot_guard:flags2.20?true bot_forum_sidebar:flags2.22?true id:long access_hash:flags.0?long first_name:flags.1?string last_name:flags.2?string username:flags.3?string phone:flags.4?string photo:flags.5?UserProfilePhoto status:flags.6?UserStatus bot_info_version:flags.14?int restriction_reason:flags.18?Vector<RestrictionReason> bot_inline_placeholder:flags.19?string lang_code:flags.22?string emoji_status:flags.30?EmojiStatus usernames:flags2.0?Vector<Username> stories_max_id:flags2.5?RecentStory color:flags2.8?PeerColor profile_color:flags2.9?PeerColor bot_active_users:flags2.12?int bot_verification_icon:flags2.14?long send_paid_messages_stars:flags2.15?long linked_community_id:flags2.21?long = User;
```

## Result type

`User`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| self | flags.10?true | flags.10 | — |  |
| contact | flags.11?true | flags.11 | — |  |
| mutual_contact | flags.12?true | flags.12 | — |  |
| deleted | flags.13?true | flags.13 | — |  |
| bot | flags.14?true | flags.14 | — |  |
| bot_chat_history | flags.15?true | flags.15 | — |  |
| bot_nochats | flags.16?true | flags.16 | — |  |
| verified | flags.17?true | flags.17 | — |  |
| restricted | flags.18?true | flags.18 | — |  |
| min | flags.20?true | flags.20 | — |  |
| bot_inline_geo | flags.21?true | flags.21 | — |  |
| support | flags.23?true | flags.23 | — |  |
| scam | flags.24?true | flags.24 | — |  |
| apply_min_photo | flags.25?true | flags.25 | — |  |
| fake | flags.26?true | flags.26 | — |  |
| bot_attach_menu | flags.27?true | flags.27 | — |  |
| premium | flags.28?true | flags.28 | — |  |
| attach_menu_enabled | flags.29?true | flags.29 | — |  |
| flags2 | # | flag word | — |  |
| bot_can_edit | flags2.1?true | flags2.1 | — |  |
| close_friend | flags2.2?true | flags2.2 | — |  |
| stories_hidden | flags2.3?true | flags2.3 | — |  |
| stories_unavailable | flags2.4?true | flags2.4 | — |  |
| contact_require_premium | flags2.10?true | flags2.10 | — |  |
| bot_business | flags2.11?true | flags2.11 | — |  |
| bot_has_main_app | flags2.13?true | flags2.13 | — |  |
| bot_forum_view | flags2.16?true | flags2.16 | — |  |
| bot_forum_can_manage_topics | flags2.17?true | flags2.17 | — |  |
| bot_can_manage_bots | flags2.18?true | flags2.18 | — |  |
| bot_guestchat | flags2.19?true | flags2.19 | — |  |
| bot_guard | flags2.20?true | flags2.20 | — |  |
| bot_forum_sidebar | flags2.22?true | flags2.22 | — |  |
| id | long | — | — |  |
| access_hash | flags.0?long | flags.0 | — |  |
| first_name | flags.1?string | flags.1 | — |  |
| last_name | flags.2?string | flags.2 | — |  |
| username | flags.3?string | flags.3 | — |  |
| phone | flags.4?string | flags.4 | — |  |
| photo | flags.5?UserProfilePhoto | flags.5 | — |  |
| status | flags.6?UserStatus | flags.6 | — |  |
| bot_info_version | flags.14?int | flags.14 | — |  |
| restriction_reason | flags.18?Vector<RestrictionReason> | flags.18 | — |  |
| bot_inline_placeholder | flags.19?string | flags.19 | — |  |
| lang_code | flags.22?string | flags.22 | — |  |
| emoji_status | flags.30?EmojiStatus | flags.30 | — |  |
| usernames | flags2.0?Vector<Username> | flags2.0 | — |  |
| stories_max_id | flags2.5?RecentStory | flags2.5 | — |  |
| color | flags2.8?PeerColor | flags2.8 | — |  |
| profile_color | flags2.9?PeerColor | flags2.9 | — |  |
| bot_active_users | flags2.12?int | flags2.12 | — |  |
| bot_verification_icon | flags2.14?long | flags2.14 | — |  |
| send_paid_messages_stars | flags2.15?long | flags2.15 | — |  |
| linked_community_id | flags2.21?long | flags2.21 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| self | 10 | Controlled by `flags`; present when this bit is set. |
| contact | 11 | Controlled by `flags`; present when this bit is set. |
| mutual_contact | 12 | Controlled by `flags`; present when this bit is set. |
| deleted | 13 | Controlled by `flags`; present when this bit is set. |
| bot | 14 | Controlled by `flags`; present when this bit is set. |
| bot_chat_history | 15 | Controlled by `flags`; present when this bit is set. |
| bot_nochats | 16 | Controlled by `flags`; present when this bit is set. |
| verified | 17 | Controlled by `flags`; present when this bit is set. |
| restricted | 18 | Controlled by `flags`; present when this bit is set. |
| min | 20 | Controlled by `flags`; present when this bit is set. |
| bot_inline_geo | 21 | Controlled by `flags`; present when this bit is set. |
| support | 23 | Controlled by `flags`; present when this bit is set. |
| scam | 24 | Controlled by `flags`; present when this bit is set. |
| apply_min_photo | 25 | Controlled by `flags`; present when this bit is set. |
| fake | 26 | Controlled by `flags`; present when this bit is set. |
| bot_attach_menu | 27 | Controlled by `flags`; present when this bit is set. |
| premium | 28 | Controlled by `flags`; present when this bit is set. |
| attach_menu_enabled | 29 | Controlled by `flags`; present when this bit is set. |
| bot_can_edit | 1 | Controlled by `flags2`; present when this bit is set. |
| close_friend | 2 | Controlled by `flags2`; present when this bit is set. |
| stories_hidden | 3 | Controlled by `flags2`; present when this bit is set. |
| stories_unavailable | 4 | Controlled by `flags2`; present when this bit is set. |
| contact_require_premium | 10 | Controlled by `flags2`; present when this bit is set. |
| bot_business | 11 | Controlled by `flags2`; present when this bit is set. |
| bot_has_main_app | 13 | Controlled by `flags2`; present when this bit is set. |
| bot_forum_view | 16 | Controlled by `flags2`; present when this bit is set. |
| bot_forum_can_manage_topics | 17 | Controlled by `flags2`; present when this bit is set. |
| bot_can_manage_bots | 18 | Controlled by `flags2`; present when this bit is set. |
| bot_guestchat | 19 | Controlled by `flags2`; present when this bit is set. |
| bot_guard | 20 | Controlled by `flags2`; present when this bit is set. |
| bot_forum_sidebar | 22 | Controlled by `flags2`; present when this bit is set. |
| access_hash | 0 | Controlled by `flags`; present when this bit is set. |
| first_name | 1 | Controlled by `flags`; present when this bit is set. |
| last_name | 2 | Controlled by `flags`; present when this bit is set. |
| username | 3 | Controlled by `flags`; present when this bit is set. |
| phone | 4 | Controlled by `flags`; present when this bit is set. |
| photo | 5 | Controlled by `flags`; present when this bit is set. |
| status | 6 | Controlled by `flags`; present when this bit is set. |
| bot_info_version | 14 | Controlled by `flags`; present when this bit is set. |
| restriction_reason | 18 | Controlled by `flags`; present when this bit is set. |
| bot_inline_placeholder | 19 | Controlled by `flags`; present when this bit is set. |
| lang_code | 22 | Controlled by `flags`; present when this bit is set. |
| emoji_status | 30 | Controlled by `flags`; present when this bit is set. |
| usernames | 0 | Controlled by `flags2`; present when this bit is set. |
| stories_max_id | 5 | Controlled by `flags2`; present when this bit is set. |
| color | 8 | Controlled by `flags2`; present when this bit is set. |
| profile_color | 9 | Controlled by `flags2`; present when this bit is set. |
| bot_active_users | 12 | Controlled by `flags2`; present when this bit is set. |
| bot_verification_icon | 14 | Controlled by `flags2`; present when this bit is set. |
| send_paid_messages_stars | 15 | Controlled by `flags2`; present when this bit is set. |
| linked_community_id | 21 | Controlled by `flags2`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import User
```

Public access: `miniproto.raw.types.User`.

## Result family

[`User`](https://edm115.github.io/miniproto/reference/telegram/types/results/user.md)

## Relationships

- Result family: [`User`](https://edm115.github.io/miniproto/reference/telegram/types/results/user.md)
- Related constructors: [`userEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-empty.md)
- Accepted by: [`account.authorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/account/authorization-form.md), [`account.autoSaveSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/auto-save-settings.md), [`account.businessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/business-chat-links.md), [`account.chatThemes`](https://edm115.github.io/miniproto/reference/telegram/types/account/chat-themes.md), [`account.connectedBots`](https://edm115.github.io/miniproto/reference/telegram/types/account/connected-bots.md), [`account.privacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/account/privacy-rules.md), [`account.resolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/resolved-business-chat-links.md), [`account.webAuthorizations`](https://edm115.github.io/miniproto/reference/telegram/types/account/web-authorizations.md), [`aicompose.tones`](https://edm115.github.io/miniproto/reference/telegram/types/aicompose/tones.md), [`attachMenuBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bots.md), [`attachMenuBotsBot`](https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bots-bot.md), [`auth.authorization`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization.md), [`bots.accessSettings`](https://edm115.github.io/miniproto/reference/telegram/types/bots/access-settings.md), [`bots.popularAppBots`](https://edm115.github.io/miniproto/reference/telegram/types/bots/popular-app-bots.md), [`channels.adminLogResults`](https://edm115.github.io/miniproto/reference/telegram/types/channels/admin-log-results.md), [`channels.channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participant.md), [`channels.channelParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participants.md), [`channels.sendAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/channels/send-as-peers.md), [`chatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite.md), [`chatlists.chatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite.md), [`chatlists.chatlistInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite-already.md), [`chatlists.chatlistUpdates`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-updates.md), [`chatlists.exportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-invites.md), [`communities.participantJoinedChats`](https://edm115.github.io/miniproto/reference/telegram/types/communities/participant-joined-chats.md), [`communities.peerLinkRequests`](https://edm115.github.io/miniproto/reference/telegram/types/communities/peer-link-requests.md), [`contacts.blocked`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked.md), [`contacts.blockedSlice`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked-slice.md), [`contacts.contactBirthdays`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/contact-birthdays.md), [`contacts.contacts`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/contacts.md), [`contacts.found`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/found.md), [`contacts.importedContacts`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/imported-contacts.md), [`contacts.resolvedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/resolved-peer.md), [`contacts.sponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/sponsored-peers.md), [`contacts.topPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers.md), [`feed.feedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages.md), [`feed.forYouFeed`](https://edm115.github.io/miniproto/reference/telegram/types/feed/for-you-feed.md), [`feed.hiddenChannels`](https://edm115.github.io/miniproto/reference/telegram/types/feed/hidden-channels.md), [`help.premiumPromo`](https://edm115.github.io/miniproto/reference/telegram/types/help/premium-promo.md), [`help.promoData`](https://edm115.github.io/miniproto/reference/telegram/types/help/promo-data.md), [`help.recentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/help/recent-me-urls.md), [`help.support`](https://edm115.github.io/miniproto/reference/telegram/types/help/support.md), [`messages.botResults`](https://edm115.github.io/miniproto/reference/telegram/types/messages/bot-results.md), [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.chatAdminsWithInvites`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-admins-with-invites.md), [`messages.chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-full.md), [`messages.chatInviteImporters`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-importers.md), [`messages.chatInviteJoinResultWebView`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-join-result-web-view.md), [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.discussionMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/discussion-message.md), [`messages.exportedChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invite.md), [`messages.exportedChatInviteReplaced`](https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invite-replaced.md), [`messages.exportedChatInvites`](https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invites.md), [`messages.forumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/messages/forum-topics.md), [`messages.highScores`](https://edm115.github.io/miniproto/reference/telegram/types/messages/high-scores.md), [`messages.inactiveChats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/inactive-chats.md), [`messages.messageReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/message-reactions-list.md), [`messages.messageViews`](https://edm115.github.io/miniproto/reference/telegram/types/messages/message-views.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`messages.peerSettings`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-settings.md), [`messages.preparedInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/prepared-inline-message.md), [`messages.quickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/messages/quick-replies.md), [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md), [`messages.searchResultsCalendar`](https://edm115.github.io/miniproto/reference/telegram/types/messages/search-results-calendar.md), [`messages.sponsoredMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sponsored-messages.md), [`messages.votesList`](https://edm115.github.io/miniproto/reference/telegram/types/messages/votes-list.md), [`messages.webPage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page.md), [`messages.webPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview.md), [`payments.checkedGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/payments/checked-gift-code.md), [`payments.connectedStarRefBots`](https://edm115.github.io/miniproto/reference/telegram/types/payments/connected-star-ref-bots.md), [`payments.paymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form.md), [`payments.paymentFormStars`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-stars.md), [`payments.paymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt.md), [`payments.paymentReceiptStars`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt-stars.md), [`payments.resaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts.md), [`payments.savedStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/saved-star-gifts.md), [`payments.starGiftActiveAuctions`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-active-auctions.md), [`payments.starGiftAuctionAcquiredGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-acquired-gifts.md), [`payments.starGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-state.md), [`payments.starGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gifts.md), [`payments.starsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-status.md), [`payments.suggestedStarRefBots`](https://edm115.github.io/miniproto/reference/telegram/types/payments/suggested-star-ref-bots.md), [`payments.uniqueStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/payments/unique-star-gift.md), [`phone.groupCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call.md), [`phone.groupCallStars`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call-stars.md), [`phone.groupParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-participants.md), [`phone.joinAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/phone/join-as-peers.md), [`phone.phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/phone-call.md), [`photos.photo`](https://edm115.github.io/miniproto/reference/telegram/types/photos/photo.md), [`photos.photos`](https://edm115.github.io/miniproto/reference/telegram/types/photos/photos.md), [`photos.photosSlice`](https://edm115.github.io/miniproto/reference/telegram/types/photos/photos-slice.md), [`premium.boostsList`](https://edm115.github.io/miniproto/reference/telegram/types/premium/boosts-list.md), [`premium.myBoosts`](https://edm115.github.io/miniproto/reference/telegram/types/premium/my-boosts.md), [`stats.megagroupStats`](https://edm115.github.io/miniproto/reference/telegram/types/stats/megagroup-stats.md), [`stats.publicForwards`](https://edm115.github.io/miniproto/reference/telegram/types/stats/public-forwards.md), [`stories.allStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories.md), [`stories.foundStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/found-stories.md), [`stories.peerStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/peer-stories.md), [`stories.stories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/stories.md), [`stories.storyReactionsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-reactions-list.md), [`stories.storyViews`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views.md), [`stories.storyViewsList`](https://edm115.github.io/miniproto/reference/telegram/types/stories/story-views-list.md), [`updates`](https://edm115.github.io/miniproto/reference/telegram/types/base/updates.md), [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md), [`updatesCombined`](https://edm115.github.io/miniproto/reference/telegram/types/base/updates-combined.md), [`urlAuthResultRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/url-auth-result-request.md), [`users.userFull`](https://edm115.github.io/miniproto/reference/telegram/types/users/user-full.md), [`users.users`](https://edm115.github.io/miniproto/reference/telegram/types/users/users.md), [`users.usersSlice`](https://edm115.github.io/miniproto/reference/telegram/types/users/users-slice.md), [`wallet.transactions`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/transactions.md), [`wallet.userAddresses`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/user-addresses.md)
- Returned by: [`account.changePhone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/change-phone.md), [`account.updateProfile()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-profile.md), [`account.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-username.md), [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md), [`bots.getAdminedBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-admined-bots.md), [`bots.setBotSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-settings.md), [`channels.getMessageAuthor()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-message-author.md), [`contacts.importContactToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-contact-token.md), [`contacts.importNoPaidMessagesToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-no-paid-messages-token.md), [`messages.getFutureChatCreatorAfterLeave()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-future-chat-creator-after-leave.md), [`users.getUsers()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-users.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

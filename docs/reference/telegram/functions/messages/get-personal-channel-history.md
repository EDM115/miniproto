---
title: "messages.getPersonalChannelHistory"
description: "Telegram function messages.getPersonalChannelHistory() returning messages.Messages."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getPersonalChannelHistory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x55fb0996"
---

## Signature

```tl
messages.getPersonalChannelHistory#55fb0996 user_id:InputUser limit:int max_id:int min_id:int hash:long = messages.Messages;
```

## Result type

`messages.Messages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | InputUser | — | — |  |
| limit | int | — | — |  |
| max_id | int | — | — |  |
| min_id | int | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetPersonalChannelHistory
```

Public access: `miniproto.raw.functions.MessagesGetPersonalChannelHistory`.

## Result family

[`messages.Messages`](/reference/telegram/types/results/messages-messages/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`USER_BOT_REQUIRED`](/reference/telegram/errors/user-bot-required/) | This method can only be called by a bot. |
| 400 | [`USER_ID_INVALID`](/reference/telegram/errors/user-id-invalid/) | The provided user ID is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputUser`](/reference/telegram/types/results/input-user/)
Known selected constructors: [`inputUser`](/reference/telegram/types/base/input-user/), [`inputUserEmpty`](/reference/telegram/types/base/input-user-empty/), [`inputUserFromMessage`](/reference/telegram/types/base/input-user-from-message/), [`inputUserSelf`](/reference/telegram/types/base/input-user-self/)

## Returned types

[`messages.Messages`](/reference/telegram/types/results/messages-messages/)
Known selected constructors: [`messages.channelMessages`](/reference/telegram/types/messages/channel-messages/), [`messages.messages`](/reference/telegram/types/messages/messages/), [`messages.messagesNotModified`](/reference/telegram/types/messages/messages-not-modified/), [`messages.messagesSlice`](/reference/telegram/types/messages/messages-slice/)

## Related methods

[`account.confirmBotConnection()`](/reference/telegram/functions/account/confirm-bot-connection/), [`account.getPaidMessagesRevenue()`](/reference/telegram/functions/account/get-paid-messages-revenue/), [`account.toggleNoPaidMessagesException()`](/reference/telegram/functions/account/toggle-no-paid-messages-exception/), [`account.updateConnectedBot()`](/reference/telegram/functions/account/update-connected-bot/), [`bots.addPreviewMedia()`](/reference/telegram/functions/bots/add-preview-media/), [`bots.addUsername()`](/reference/telegram/functions/bots/add-username/), [`bots.allowSendMessage()`](/reference/telegram/functions/bots/allow-send-message/), [`bots.canSendMessage()`](/reference/telegram/functions/bots/can-send-message/), [`bots.checkDownloadFileParams()`](/reference/telegram/functions/bots/check-download-file-params/), [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/), [`bots.deletePreviewMedia()`](/reference/telegram/functions/bots/delete-preview-media/), [`bots.editAccessSettings()`](/reference/telegram/functions/bots/edit-access-settings/), [`bots.editPreviewMedia()`](/reference/telegram/functions/bots/edit-preview-media/), [`bots.editProfileWidgetChatData()`](/reference/telegram/functions/bots/edit-profile-widget-chat-data/), [`bots.exportBotToken()`](/reference/telegram/functions/bots/export-bot-token/), [`bots.getAccessSettings()`](/reference/telegram/functions/bots/get-access-settings/), [`bots.getBotInfo()`](/reference/telegram/functions/bots/get-bot-info/), [`bots.getBotMenuButton()`](/reference/telegram/functions/bots/get-bot-menu-button/), [`bots.getBotRecommendations()`](/reference/telegram/functions/bots/get-bot-recommendations/), [`bots.getPreviewInfo()`](/reference/telegram/functions/bots/get-preview-info/), [`bots.getPreviewMedias()`](/reference/telegram/functions/bots/get-preview-medias/), [`bots.getProfileWidgetPublicData()`](/reference/telegram/functions/bots/get-profile-widget-public-data/), [`bots.getProfileWidgetQueryAnswer()`](/reference/telegram/functions/bots/get-profile-widget-query-answer/), [`bots.getRequestedWebViewButton()`](/reference/telegram/functions/bots/get-requested-web-view-button/), [`bots.invokeWebViewCustomMethod()`](/reference/telegram/functions/bots/invoke-web-view-custom-method/), [`bots.removeUsername()`](/reference/telegram/functions/bots/remove-username/), [`bots.reorderPreviewMedias()`](/reference/telegram/functions/bots/reorder-preview-medias/), [`bots.reorderUsernames()`](/reference/telegram/functions/bots/reorder-usernames/), [`bots.requestWebViewButton()`](/reference/telegram/functions/bots/request-web-view-button/), [`bots.setBotInfo()`](/reference/telegram/functions/bots/set-bot-info/), [`bots.setBotMenuButton()`](/reference/telegram/functions/bots/set-bot-menu-button/), [`bots.setBotSettings()`](/reference/telegram/functions/bots/set-bot-settings/), [`bots.setCustomVerification()`](/reference/telegram/functions/bots/set-custom-verification/), [`bots.toggleUserEmojiStatusPermission()`](/reference/telegram/functions/bots/toggle-user-emoji-status-permission/), [`bots.toggleUsername()`](/reference/telegram/functions/bots/toggle-username/), [`bots.updateStarRefProgram()`](/reference/telegram/functions/bots/update-star-ref-program/), [`bots.updateUserEmojiStatus()`](/reference/telegram/functions/bots/update-user-emoji-status/), [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.getAdminLog()`](/reference/telegram/functions/channels/get-admin-log/), [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.searchPosts()`](/reference/telegram/functions/channels/search-posts/), [`channels.toggleJoinRequest()`](/reference/telegram/functions/channels/toggle-join-request/), [`contacts.acceptContact()`](/reference/telegram/functions/contacts/accept-contact/), [`contacts.addContact()`](/reference/telegram/functions/contacts/add-contact/), [`contacts.deleteContacts()`](/reference/telegram/functions/contacts/delete-contacts/), [`contacts.importNoPaidMessagesToken()`](/reference/telegram/functions/contacts/import-no-paid-messages-token/), [`contacts.updateContactNote()`](/reference/telegram/functions/contacts/update-contact-note/), [`ephemeral.deleteMessage()`](/reference/telegram/functions/ephemeral/delete-message/), [`ephemeral.editMessage()`](/reference/telegram/functions/ephemeral/edit-message/), [`ephemeral.sendMessage()`](/reference/telegram/functions/ephemeral/send-message/), [`help.editUserInfo()`](/reference/telegram/functions/help/edit-user-info/), [`help.getUserInfo()`](/reference/telegram/functions/help/get-user-info/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/), [`messages.deleteChatUser()`](/reference/telegram/functions/messages/delete-chat-user/), [`messages.deleteRevokedExportedChatInvites()`](/reference/telegram/functions/messages/delete-revoked-exported-chat-invites/), [`messages.editChatAdmin()`](/reference/telegram/functions/messages/edit-chat-admin/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.getAttachMenuBot()`](/reference/telegram/functions/messages/get-attach-menu-bot/), [`messages.getChatInviteImporters()`](/reference/telegram/functions/messages/get-chat-invite-importers/), [`messages.getCommonChats()`](/reference/telegram/functions/messages/get-common-chats/), [`messages.getExportedChatInvites()`](/reference/telegram/functions/messages/get-exported-chat-invites/), [`messages.getGameHighScores()`](/reference/telegram/functions/messages/get-game-high-scores/), [`messages.getHistory()`](/reference/telegram/functions/messages/get-history/), [`messages.getInlineBotResults()`](/reference/telegram/functions/messages/get-inline-bot-results/), [`messages.getInlineGameHighScores()`](/reference/telegram/functions/messages/get-inline-game-high-scores/), [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/), [`messages.getPreparedInlineMessage()`](/reference/telegram/functions/messages/get-prepared-inline-message/), [`messages.getQuickReplyMessages()`](/reference/telegram/functions/messages/get-quick-reply-messages/), [`messages.getRecentLocations()`](/reference/telegram/functions/messages/get-recent-locations/), [`messages.getReplies()`](/reference/telegram/functions/messages/get-replies/), [`messages.getRichMessage()`](/reference/telegram/functions/messages/get-rich-message/), [`messages.getSavedHistory()`](/reference/telegram/functions/messages/get-saved-history/), [`messages.getScheduledHistory()`](/reference/telegram/functions/messages/get-scheduled-history/), [`messages.getScheduledMessages()`](/reference/telegram/functions/messages/get-scheduled-messages/), [`messages.getUnreadMentions()`](/reference/telegram/functions/messages/get-unread-mentions/), [`messages.getUnreadPollVotes()`](/reference/telegram/functions/messages/get-unread-poll-votes/), [`messages.getUnreadReactions()`](/reference/telegram/functions/messages/get-unread-reactions/), [`messages.hideChatJoinRequest()`](/reference/telegram/functions/messages/hide-chat-join-request/), [`messages.inviteUsersToBot()`](/reference/telegram/functions/messages/invite-users-to-bot/), [`messages.prolongWebView()`](/reference/telegram/functions/messages/prolong-web-view/), [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/), [`messages.requestMainWebView()`](/reference/telegram/functions/messages/request-main-web-view/), [`messages.requestSimpleWebView()`](/reference/telegram/functions/messages/request-simple-web-view/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/), [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/), [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/), [`messages.searchSentMedia()`](/reference/telegram/functions/messages/search-sent-media/), [`messages.sendWebViewData()`](/reference/telegram/functions/messages/send-web-view-data/), [`messages.setGameScore()`](/reference/telegram/functions/messages/set-game-score/), [`messages.setInlineGameScore()`](/reference/telegram/functions/messages/set-inline-game-score/), [`messages.startBot()`](/reference/telegram/functions/messages/start-bot/), [`messages.toggleBotInAttachMenu()`](/reference/telegram/functions/messages/toggle-bot-in-attach-menu/), [`payments.botCancelStarsSubscription()`](/reference/telegram/functions/payments/bot-cancel-stars-subscription/), [`payments.connectStarRefBot()`](/reference/telegram/functions/payments/connect-star-ref-bot/), [`payments.getConnectedStarRefBot()`](/reference/telegram/functions/payments/get-connected-star-ref-bot/), [`payments.getStarsGiftOptions()`](/reference/telegram/functions/payments/get-stars-gift-options/), [`payments.refundStarsCharge()`](/reference/telegram/functions/payments/refund-stars-charge/), [`phone.inviteConferenceCallParticipant()`](/reference/telegram/functions/phone/invite-conference-call-participant/), [`phone.inviteToGroupCall()`](/reference/telegram/functions/phone/invite-to-group-call/), [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/), [`photos.getUserPhotos()`](/reference/telegram/functions/photos/get-user-photos/), [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/), [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/), [`premium.getUserBoosts()`](/reference/telegram/functions/premium/get-user-boosts/), [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/), [`users.getFullUser()`](/reference/telegram/functions/users/get-full-user/), [`users.getRequirementsToContact()`](/reference/telegram/functions/users/get-requirements-to-contact/), [`users.getSavedMusic()`](/reference/telegram/functions/users/get-saved-music/), [`users.getSavedMusicByID()`](/reference/telegram/functions/users/get-saved-music-by-id/), [`users.getUsers()`](/reference/telegram/functions/users/get-users/), [`users.setSecureValueErrors()`](/reference/telegram/functions/users/set-secure-value-errors/), [`users.suggestBirthday()`](/reference/telegram/functions/users/suggest-birthday/), [`wallet.getUserAddresses()`](/reference/telegram/functions/wallet/get-user-addresses/), [`wallet.sendTransfer()`](/reference/telegram/functions/wallet/send-transfer/)

## Availability evidence

- bot only

[Schema sources](/reference/telegram/#provenance)

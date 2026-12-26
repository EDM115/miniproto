# Telegram functions: bots

Source: https://edm115.github.io/miniproto/reference/telegram/functions/bots/

## Declarations

- [`bots.addPreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/add-preview-media.md): `BotPreviewMedia`
- [`bots.addUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/add-username.md): `Bool`
- [`bots.allowSendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/allow-send-message.md): `Updates`
- [`bots.answerWebhookJSONQuery()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/answer-webhook-jsonquery.md): `Bool`
- [`bots.canSendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/can-send-message.md): `Bool`
- [`bots.checkDownloadFileParams()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/check-download-file-params.md): `Bool`
- [`bots.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/check-username.md): `Bool`
- [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md): `User`
- [`bots.deletePreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/delete-preview-media.md): `Bool`
- [`bots.editAccessSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/edit-access-settings.md): `Bool`
- [`bots.editPreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/edit-preview-media.md): `BotPreviewMedia`
- [`bots.editProfileWidgetChatData()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/edit-profile-widget-chat-data.md): `Bool`
- [`bots.editProfileWidgetData()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/edit-profile-widget-data.md): `Bool`
- [`bots.exportBotToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/export-bot-token.md): `bots.ExportedBotToken`
- [`bots.getAccessSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-access-settings.md): `bots.AccessSettings`
- [`bots.getAdminedBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-admined-bots.md): `Vector<User>`
- [`bots.getBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-commands.md): `Vector<BotCommand>`
- [`bots.getBotInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-info.md): `bots.BotInfo`
- [`bots.getBotMenuButton()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-menu-button.md): `BotMenuButton`
- [`bots.getBotRecommendations()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-recommendations.md): `users.Users`
- [`bots.getPopularAppBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-popular-app-bots.md): `bots.PopularAppBots`
- [`bots.getPreviewInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-preview-info.md): `bots.PreviewInfo`
- [`bots.getPreviewMedias()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-preview-medias.md): `Vector<BotPreviewMedia>`
- [`bots.getProfileWidgetPublicData()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-profile-widget-public-data.md): `messages.WidgetPublicData`
- [`bots.getProfileWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-profile-widget-query-answer.md): `messages.BotWidgetQueryAnswer`
- [`bots.getRequestedWebViewButton()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-requested-web-view-button.md): `KeyboardButton`
- [`bots.invokeWebViewCustomMethod()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/invoke-web-view-custom-method.md): `DataJSON`
- [`bots.removeUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/remove-username.md): `Bool`
- [`bots.reorderPreviewMedias()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/reorder-preview-medias.md): `Bool`
- [`bots.reorderUsernames()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/reorder-usernames.md): `Bool`
- [`bots.requestWebViewButton()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/request-web-view-button.md): `bots.RequestedButton`
- [`bots.resetBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/reset-bot-commands.md): `Bool`
- [`bots.sendCustomRequest()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/send-custom-request.md): `DataJSON`
- [`bots.setBotBroadcastDefaultAdminRights()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-broadcast-default-admin-rights.md): `Bool`
- [`bots.setBotCommands()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-commands.md): `Bool`
- [`bots.setBotGroupDefaultAdminRights()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-group-default-admin-rights.md): `Bool`
- [`bots.setBotInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-info.md): `Bool`
- [`bots.setBotMenuButton()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-menu-button.md): `Bool`
- [`bots.setBotSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-settings.md): `User`
- [`bots.setCustomVerification()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-custom-verification.md): `Bool`
- [`bots.setJoinChatResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-join-chat-results.md): `Bool`
- [`bots.toggleUserEmojiStatusPermission()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/toggle-user-emoji-status-permission.md): `Bool`
- [`bots.toggleUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/toggle-username.md): `Bool`
- [`bots.updateStarRefProgram()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/update-star-ref-program.md): `StarRefProgram`
- [`bots.updateUserEmojiStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/update-user-emoji-status.md): `Bool`

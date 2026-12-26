---
title: "Telegram functions"
description: "Browse Telegram functions by declaration name."
generated: true
editUrl: false
language: "telegram"
kind: "index"
qualified_name: "telegram.functions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "functions"
layer: 238
schema_source: "tdlib"
---

## account

Open [`account`](/reference/telegram/functions/account/) on its own (129 functions).

- [`account.acceptAuthorization()`](/reference/telegram/functions/account/accept-authorization/): `Bool`
- [`account.cancelPasswordEmail()`](/reference/telegram/functions/account/cancel-password-email/): `Bool`
- [`account.changeAuthorizationSettings()`](/reference/telegram/functions/account/change-authorization-settings/): `Bool`
- [`account.changePhone()`](/reference/telegram/functions/account/change-phone/): `User`
- [`account.checkUsername()`](/reference/telegram/functions/account/check-username/): `Bool`
- [`account.clearRecentEmojiStatuses()`](/reference/telegram/functions/account/clear-recent-emoji-statuses/): `Bool`
- [`account.confirmBotConnection()`](/reference/telegram/functions/account/confirm-bot-connection/): `Bool`
- [`account.confirmPasswordEmail()`](/reference/telegram/functions/account/confirm-password-email/): `Bool`
- [`account.confirmPhone()`](/reference/telegram/functions/account/confirm-phone/): `Bool`
- [`account.createBusinessChatLink()`](/reference/telegram/functions/account/create-business-chat-link/): `BusinessChatLink`
- [`account.createTheme()`](/reference/telegram/functions/account/create-theme/): `Theme`
- [`account.declinePasswordReset()`](/reference/telegram/functions/account/decline-password-reset/): `Bool`
- [`account.deleteAccount()`](/reference/telegram/functions/account/delete-account/): `Bool`
- [`account.deleteAutoSaveExceptions()`](/reference/telegram/functions/account/delete-auto-save-exceptions/): `Bool`
- [`account.deleteBusinessChatLink()`](/reference/telegram/functions/account/delete-business-chat-link/): `Bool`
- [`account.deletePasskey()`](/reference/telegram/functions/account/delete-passkey/): `Bool`
- [`account.deleteSecureValue()`](/reference/telegram/functions/account/delete-secure-value/): `Bool`
- [`account.deleteWebBrowserSettingsExceptions()`](/reference/telegram/functions/account/delete-web-browser-settings-exceptions/): `account.WebBrowserSettings`
- [`account.disablePeerConnectedBot()`](/reference/telegram/functions/account/disable-peer-connected-bot/): `Bool`
- [`account.editBusinessChatLink()`](/reference/telegram/functions/account/edit-business-chat-link/): `BusinessChatLink`
- [`account.finishTakeoutSession()`](/reference/telegram/functions/account/finish-takeout-session/): `Bool`
- [`account.getAccountTTL()`](/reference/telegram/functions/account/get-account-ttl/): `AccountDaysTTL`
- [`account.getAllSecureValues()`](/reference/telegram/functions/account/get-all-secure-values/): `Vector<SecureValue>`
- [`account.getAuthorizationForm()`](/reference/telegram/functions/account/get-authorization-form/): `account.AuthorizationForm`
- [`account.getAuthorizations()`](/reference/telegram/functions/account/get-authorizations/): `account.Authorizations`
- [`account.getAutoDownloadSettings()`](/reference/telegram/functions/account/get-auto-download-settings/): `account.AutoDownloadSettings`
- [`account.getAutoSaveSettings()`](/reference/telegram/functions/account/get-auto-save-settings/): `account.AutoSaveSettings`
- [`account.getBotBusinessConnection()`](/reference/telegram/functions/account/get-bot-business-connection/): `Updates`
- [`account.getBusinessChatLinks()`](/reference/telegram/functions/account/get-business-chat-links/): `account.BusinessChatLinks`
- [`account.getChannelDefaultEmojiStatuses()`](/reference/telegram/functions/account/get-channel-default-emoji-statuses/): `account.EmojiStatuses`
- [`account.getChannelRestrictedStatusEmojis()`](/reference/telegram/functions/account/get-channel-restricted-status-emojis/): `EmojiList`
- [`account.getChatThemes()`](/reference/telegram/functions/account/get-chat-themes/): `account.Themes`
- [`account.getCollectibleEmojiStatuses()`](/reference/telegram/functions/account/get-collectible-emoji-statuses/): `account.EmojiStatuses`
- [`account.getConnectedBots()`](/reference/telegram/functions/account/get-connected-bots/): `account.ConnectedBots`
- [`account.getContactSignUpNotification()`](/reference/telegram/functions/account/get-contact-sign-up-notification/): `Bool`
- [`account.getContentSettings()`](/reference/telegram/functions/account/get-content-settings/): `account.ContentSettings`
- [`account.getDefaultBackgroundEmojis()`](/reference/telegram/functions/account/get-default-background-emojis/): `EmojiList`
- [`account.getDefaultEmojiStatuses()`](/reference/telegram/functions/account/get-default-emoji-statuses/): `account.EmojiStatuses`
- [`account.getDefaultGroupPhotoEmojis()`](/reference/telegram/functions/account/get-default-group-photo-emojis/): `EmojiList`
- [`account.getDefaultProfilePhotoEmojis()`](/reference/telegram/functions/account/get-default-profile-photo-emojis/): `EmojiList`
- [`account.getGlobalPrivacySettings()`](/reference/telegram/functions/account/get-global-privacy-settings/): `GlobalPrivacySettings`
- [`account.getMultiWallPapers()`](/reference/telegram/functions/account/get-multi-wall-papers/): `Vector<WallPaper>`
- [`account.getNotifyExceptions()`](/reference/telegram/functions/account/get-notify-exceptions/): `Updates`
- [`account.getNotifySettings()`](/reference/telegram/functions/account/get-notify-settings/): `PeerNotifySettings`
- [`account.getPaidMessagesRevenue()`](/reference/telegram/functions/account/get-paid-messages-revenue/): `account.PaidMessagesRevenue`
- [`account.getPasskeys()`](/reference/telegram/functions/account/get-passkeys/): `account.Passkeys`
- [`account.getPassword()`](/reference/telegram/functions/account/get-password/): `account.Password`
- [`account.getPasswordSettings()`](/reference/telegram/functions/account/get-password-settings/): `account.PasswordSettings`
- [`account.getPrivacy()`](/reference/telegram/functions/account/get-privacy/): `account.PrivacyRules`
- [`account.getReactionsNotifySettings()`](/reference/telegram/functions/account/get-reactions-notify-settings/): `ReactionsNotifySettings`
- [`account.getRecentEmojiStatuses()`](/reference/telegram/functions/account/get-recent-emoji-statuses/): `account.EmojiStatuses`
- [`account.getSavedMusicIds()`](/reference/telegram/functions/account/get-saved-music-ids/): `account.SavedMusicIds`
- [`account.getSavedRingtones()`](/reference/telegram/functions/account/get-saved-ringtones/): `account.SavedRingtones`
- [`account.getSecureValue()`](/reference/telegram/functions/account/get-secure-value/): `Vector<SecureValue>`
- [`account.getTheme()`](/reference/telegram/functions/account/get-theme/): `Theme`
- [`account.getThemes()`](/reference/telegram/functions/account/get-themes/): `account.Themes`
- [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/): `account.TmpPassword`
- [`account.getUniqueGiftChatThemes()`](/reference/telegram/functions/account/get-unique-gift-chat-themes/): `account.ChatThemes`
- [`account.getWallPaper()`](/reference/telegram/functions/account/get-wall-paper/): `WallPaper`
- [`account.getWallPapers()`](/reference/telegram/functions/account/get-wall-papers/): `account.WallPapers`
- [`account.getWebAuthorizations()`](/reference/telegram/functions/account/get-web-authorizations/): `account.WebAuthorizations`
- [`account.getWebBrowserSettings()`](/reference/telegram/functions/account/get-web-browser-settings/): `account.WebBrowserSettings`
- [`account.initPasskeyRegistration()`](/reference/telegram/functions/account/init-passkey-registration/): `account.PasskeyRegistrationOptions`
- [`account.initTakeoutSession()`](/reference/telegram/functions/account/init-takeout-session/): `account.Takeout`
- [`account.installTheme()`](/reference/telegram/functions/account/install-theme/): `Bool`
- [`account.installWallPaper()`](/reference/telegram/functions/account/install-wall-paper/): `Bool`
- [`account.invalidateSignInCodes()`](/reference/telegram/functions/account/invalidate-sign-in-codes/): `Bool`
- [`account.registerDevice()`](/reference/telegram/functions/account/register-device/): `Bool`
- [`account.registerPasskey()`](/reference/telegram/functions/account/register-passkey/): `Passkey`
- [`account.reorderUsernames()`](/reference/telegram/functions/account/reorder-usernames/): `Bool`
- [`account.reportPeer()`](/reference/telegram/functions/account/report-peer/): `Bool`
- [`account.reportProfilePhoto()`](/reference/telegram/functions/account/report-profile-photo/): `Bool`
- [`account.reportSimBindDiagnostics()`](/reference/telegram/functions/account/report-sim-bind-diagnostics/): `Updates`
- [`account.resendPasswordEmail()`](/reference/telegram/functions/account/resend-password-email/): `Bool`
- [`account.resetAuthorization()`](/reference/telegram/functions/account/reset-authorization/): `Bool`
- [`account.resetNotifySettings()`](/reference/telegram/functions/account/reset-notify-settings/): `Bool`
- [`account.resetPassword()`](/reference/telegram/functions/account/reset-password/): `account.ResetPasswordResult`
- [`account.resetWallPapers()`](/reference/telegram/functions/account/reset-wall-papers/): `Bool`
- [`account.resetWebAuthorization()`](/reference/telegram/functions/account/reset-web-authorization/): `Bool`
- [`account.resetWebAuthorizations()`](/reference/telegram/functions/account/reset-web-authorizations/): `Bool`
- [`account.resolveBusinessChatLink()`](/reference/telegram/functions/account/resolve-business-chat-link/): `account.ResolvedBusinessChatLinks`
- [`account.saveAutoDownloadSettings()`](/reference/telegram/functions/account/save-auto-download-settings/): `Bool`
- [`account.saveAutoSaveSettings()`](/reference/telegram/functions/account/save-auto-save-settings/): `Bool`
- [`account.saveMusic()`](/reference/telegram/functions/account/save-music/): `Bool`
- [`account.saveRingtone()`](/reference/telegram/functions/account/save-ringtone/): `account.SavedRingtone`
- [`account.saveSecureValue()`](/reference/telegram/functions/account/save-secure-value/): `SecureValue`
- [`account.saveTheme()`](/reference/telegram/functions/account/save-theme/): `Bool`
- [`account.saveWallPaper()`](/reference/telegram/functions/account/save-wall-paper/): `Bool`
- [`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/): `auth.SentCode`
- [`account.sendConfirmPhoneCode()`](/reference/telegram/functions/account/send-confirm-phone-code/): `auth.SentCode`
- [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/): `account.SentEmailCode`
- [`account.sendVerifyPhoneCode()`](/reference/telegram/functions/account/send-verify-phone-code/): `auth.SentCode`
- [`account.setAccountTTL()`](/reference/telegram/functions/account/set-account-ttl/): `Bool`
- [`account.setAuthorizationTTL()`](/reference/telegram/functions/account/set-authorization-ttl/): `Bool`
- [`account.setContactSignUpNotification()`](/reference/telegram/functions/account/set-contact-sign-up-notification/): `Bool`
- [`account.setContentSettings()`](/reference/telegram/functions/account/set-content-settings/): `Bool`
- [`account.setGlobalPrivacySettings()`](/reference/telegram/functions/account/set-global-privacy-settings/): `GlobalPrivacySettings`
- [`account.setMainProfileTab()`](/reference/telegram/functions/account/set-main-profile-tab/): `Bool`
- [`account.setPrivacy()`](/reference/telegram/functions/account/set-privacy/): `account.PrivacyRules`
- [`account.setReactionsNotifySettings()`](/reference/telegram/functions/account/set-reactions-notify-settings/): `ReactionsNotifySettings`
- [`account.toggleConnectedBotPaused()`](/reference/telegram/functions/account/toggle-connected-bot-paused/): `Bool`
- [`account.toggleNoPaidMessagesException()`](/reference/telegram/functions/account/toggle-no-paid-messages-exception/): `Bool`
- [`account.toggleSponsoredMessages()`](/reference/telegram/functions/account/toggle-sponsored-messages/): `Bool`
- [`account.toggleUsername()`](/reference/telegram/functions/account/toggle-username/): `Bool`
- [`account.toggleWebBrowserSettingsException()`](/reference/telegram/functions/account/toggle-web-browser-settings-exception/): `Updates`
- [`account.unregisterDevice()`](/reference/telegram/functions/account/unregister-device/): `Bool`
- [`account.updateBirthday()`](/reference/telegram/functions/account/update-birthday/): `Bool`
- [`account.updateBusinessAwayMessage()`](/reference/telegram/functions/account/update-business-away-message/): `Bool`
- [`account.updateBusinessGreetingMessage()`](/reference/telegram/functions/account/update-business-greeting-message/): `Bool`
- [`account.updateBusinessIntro()`](/reference/telegram/functions/account/update-business-intro/): `Bool`
- [`account.updateBusinessLocation()`](/reference/telegram/functions/account/update-business-location/): `Bool`
- [`account.updateBusinessWorkHours()`](/reference/telegram/functions/account/update-business-work-hours/): `Bool`
- [`account.updateColor()`](/reference/telegram/functions/account/update-color/): `Bool`
- [`account.updateConnectedBot()`](/reference/telegram/functions/account/update-connected-bot/): `Updates`
- [`account.updateDeviceLocked()`](/reference/telegram/functions/account/update-device-locked/): `Bool`
- [`account.updateEmojiStatus()`](/reference/telegram/functions/account/update-emoji-status/): `Bool`
- [`account.updateNotifySettings()`](/reference/telegram/functions/account/update-notify-settings/): `Bool`
- [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/): `Bool`
- [`account.updatePersonalChannel()`](/reference/telegram/functions/account/update-personal-channel/): `Bool`
- [`account.updateProfile()`](/reference/telegram/functions/account/update-profile/): `User`
- [`account.updateStatus()`](/reference/telegram/functions/account/update-status/): `Bool`
- [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/): `Theme`
- [`account.updateUsername()`](/reference/telegram/functions/account/update-username/): `User`
- [`account.updateWebBrowserSettings()`](/reference/telegram/functions/account/update-web-browser-settings/): `account.WebBrowserSettings`
- [`account.uploadRingtone()`](/reference/telegram/functions/account/upload-ringtone/): `Document`
- [`account.uploadTheme()`](/reference/telegram/functions/account/upload-theme/): `Document`
- [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/): `WallPaper`
- [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/): `account.EmailVerified`
- [`account.verifyPhone()`](/reference/telegram/functions/account/verify-phone/): `Bool`

## aicompose

Open [`aicompose`](/reference/telegram/functions/aicompose/) on its own (8 functions).

- [`aicompose.createTone()`](/reference/telegram/functions/aicompose/create-tone/): `AiComposeTone`
- [`aicompose.deleteTone()`](/reference/telegram/functions/aicompose/delete-tone/): `Bool`
- [`aicompose.getTone()`](/reference/telegram/functions/aicompose/get-tone/): `aicompose.Tones`
- [`aicompose.getToneExample()`](/reference/telegram/functions/aicompose/get-tone-example/): `AiComposeToneExample`
- [`aicompose.getTones()`](/reference/telegram/functions/aicompose/get-tones/): `aicompose.Tones`
- [`aicompose.saveTone()`](/reference/telegram/functions/aicompose/save-tone/): `Bool`
- [`aicompose.setChatStyle()`](/reference/telegram/functions/aicompose/set-chat-style/): `Bool`
- [`aicompose.updateTone()`](/reference/telegram/functions/aicompose/update-tone/): `AiComposeTone`

## auth

Open [`auth`](/reference/telegram/functions/auth/) on its own (30 functions).

- [`auth.acceptLoginToken()`](/reference/telegram/functions/auth/accept-login-token/): `Authorization`
- [`auth.bindTempAuthKey()`](/reference/telegram/functions/auth/bind-temp-auth-key/): `Bool`
- [`auth.cancelCode()`](/reference/telegram/functions/auth/cancel-code/): `Bool`
- [`auth.cancelWebTokenAuthorization()`](/reference/telegram/functions/auth/cancel-web-token-authorization/): `Bool`
- [`auth.checkPaidAuth()`](/reference/telegram/functions/auth/check-paid-auth/): `auth.SentCode`
- [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/): `auth.Authorization`
- [`auth.checkRecoveryPassword()`](/reference/telegram/functions/auth/check-recovery-password/): `Bool`
- [`auth.dropTempAuthKeys()`](/reference/telegram/functions/auth/drop-temp-auth-keys/): `Bool`
- [`auth.exportAuthorization()`](/reference/telegram/functions/auth/export-authorization/): `auth.ExportedAuthorization`
- [`auth.exportLoginToken()`](/reference/telegram/functions/auth/export-login-token/): `auth.LoginToken`
- [`auth.finishFirebasePnvLogin()`](/reference/telegram/functions/auth/finish-firebase-pnv-login/): `auth.Authorization`
- [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/): `auth.Authorization`
- [`auth.firebasePnvSignUp()`](/reference/telegram/functions/auth/firebase-pnv-sign-up/): `auth.Authorization`
- [`auth.importAuthorization()`](/reference/telegram/functions/auth/import-authorization/): `auth.Authorization`
- [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/): `auth.Authorization`
- [`auth.importLoginToken()`](/reference/telegram/functions/auth/import-login-token/): `auth.LoginToken`
- [`auth.importWebTokenAuthorization()`](/reference/telegram/functions/auth/import-web-token-authorization/): `auth.Authorization`
- [`auth.initFirebasePnvLogin()`](/reference/telegram/functions/auth/init-firebase-pnv-login/): `auth.FirebasePnvIntent`
- [`auth.initPasskeyLogin()`](/reference/telegram/functions/auth/init-passkey-login/): `auth.PasskeyLoginOptions`
- [`auth.logOut()`](/reference/telegram/functions/auth/log-out/): `auth.LoggedOut`
- [`auth.recoverPassword()`](/reference/telegram/functions/auth/recover-password/): `auth.Authorization`
- [`auth.reportMissingCode()`](/reference/telegram/functions/auth/report-missing-code/): `Bool`
- [`auth.requestFirebaseSms()`](/reference/telegram/functions/auth/request-firebase-sms/): `Bool`
- [`auth.requestPasswordRecovery()`](/reference/telegram/functions/auth/request-password-recovery/): `auth.PasswordRecovery`
- [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/): `auth.SentCode`
- [`auth.resetAuthorizations()`](/reference/telegram/functions/auth/reset-authorizations/): `Bool`
- [`auth.resetLoginEmail()`](/reference/telegram/functions/auth/reset-login-email/): `auth.SentCode`
- [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/): `auth.SentCode`
- [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/): `auth.Authorization`
- [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/): `auth.Authorization`

## base

Open [`base`](/reference/telegram/functions/base/) on its own (15 functions).

- [`initConnection()`](/reference/telegram/functions/base/init-connection/): `X`
- [`invokeAfterMsg()`](/reference/telegram/functions/base/invoke-after-msg/): `X`
- [`invokeAfterMsgs()`](/reference/telegram/functions/base/invoke-after-msgs/): `X`
- [`invokeWithApnsSecret()`](/reference/telegram/functions/base/invoke-with-apns-secret/): `X`
- [`invokeWithApnsSecretPrefix()`](/reference/telegram/functions/base/invoke-with-apns-secret-prefix/): `Error`
- [`invokeWithBusinessConnection()`](/reference/telegram/functions/base/invoke-with-business-connection/): `X`
- [`invokeWithBusinessConnectionPrefix()`](/reference/telegram/functions/base/invoke-with-business-connection-prefix/): `Error`
- [`invokeWithGooglePlayIntegrity()`](/reference/telegram/functions/base/invoke-with-google-play-integrity/): `X`
- [`invokeWithGooglePlayIntegrityPrefix()`](/reference/telegram/functions/base/invoke-with-google-play-integrity-prefix/): `Error`
- [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/): `X`
- [`invokeWithMessagesRange()`](/reference/telegram/functions/base/invoke-with-messages-range/): `X`
- [`invokeWithReCaptcha()`](/reference/telegram/functions/base/invoke-with-re-captcha/): `X`
- [`invokeWithReCaptchaPrefix()`](/reference/telegram/functions/base/invoke-with-re-captcha-prefix/): `Error`
- [`invokeWithTakeout()`](/reference/telegram/functions/base/invoke-with-takeout/): `X`
- [`invokeWithoutUpdates()`](/reference/telegram/functions/base/invoke-without-updates/): `X`

## bots

Open [`bots`](/reference/telegram/functions/bots/) on its own (45 functions).

- [`bots.addPreviewMedia()`](/reference/telegram/functions/bots/add-preview-media/): `BotPreviewMedia`
- [`bots.addUsername()`](/reference/telegram/functions/bots/add-username/): `Bool`
- [`bots.allowSendMessage()`](/reference/telegram/functions/bots/allow-send-message/): `Updates`
- [`bots.answerWebhookJSONQuery()`](/reference/telegram/functions/bots/answer-webhook-jsonquery/): `Bool`
- [`bots.canSendMessage()`](/reference/telegram/functions/bots/can-send-message/): `Bool`
- [`bots.checkDownloadFileParams()`](/reference/telegram/functions/bots/check-download-file-params/): `Bool`
- [`bots.checkUsername()`](/reference/telegram/functions/bots/check-username/): `Bool`
- [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/): `User`
- [`bots.deletePreviewMedia()`](/reference/telegram/functions/bots/delete-preview-media/): `Bool`
- [`bots.editAccessSettings()`](/reference/telegram/functions/bots/edit-access-settings/): `Bool`
- [`bots.editPreviewMedia()`](/reference/telegram/functions/bots/edit-preview-media/): `BotPreviewMedia`
- [`bots.editProfileWidgetChatData()`](/reference/telegram/functions/bots/edit-profile-widget-chat-data/): `Bool`
- [`bots.editProfileWidgetData()`](/reference/telegram/functions/bots/edit-profile-widget-data/): `Bool`
- [`bots.exportBotToken()`](/reference/telegram/functions/bots/export-bot-token/): `bots.ExportedBotToken`
- [`bots.getAccessSettings()`](/reference/telegram/functions/bots/get-access-settings/): `bots.AccessSettings`
- [`bots.getAdminedBots()`](/reference/telegram/functions/bots/get-admined-bots/): `Vector<User>`
- [`bots.getBotCommands()`](/reference/telegram/functions/bots/get-bot-commands/): `Vector<BotCommand>`
- [`bots.getBotInfo()`](/reference/telegram/functions/bots/get-bot-info/): `bots.BotInfo`
- [`bots.getBotMenuButton()`](/reference/telegram/functions/bots/get-bot-menu-button/): `BotMenuButton`
- [`bots.getBotRecommendations()`](/reference/telegram/functions/bots/get-bot-recommendations/): `users.Users`
- [`bots.getPopularAppBots()`](/reference/telegram/functions/bots/get-popular-app-bots/): `bots.PopularAppBots`
- [`bots.getPreviewInfo()`](/reference/telegram/functions/bots/get-preview-info/): `bots.PreviewInfo`
- [`bots.getPreviewMedias()`](/reference/telegram/functions/bots/get-preview-medias/): `Vector<BotPreviewMedia>`
- [`bots.getProfileWidgetPublicData()`](/reference/telegram/functions/bots/get-profile-widget-public-data/): `messages.WidgetPublicData`
- [`bots.getProfileWidgetQueryAnswer()`](/reference/telegram/functions/bots/get-profile-widget-query-answer/): `messages.BotWidgetQueryAnswer`
- [`bots.getRequestedWebViewButton()`](/reference/telegram/functions/bots/get-requested-web-view-button/): `KeyboardButton`
- [`bots.invokeWebViewCustomMethod()`](/reference/telegram/functions/bots/invoke-web-view-custom-method/): `DataJSON`
- [`bots.removeUsername()`](/reference/telegram/functions/bots/remove-username/): `Bool`
- [`bots.reorderPreviewMedias()`](/reference/telegram/functions/bots/reorder-preview-medias/): `Bool`
- [`bots.reorderUsernames()`](/reference/telegram/functions/bots/reorder-usernames/): `Bool`
- [`bots.requestWebViewButton()`](/reference/telegram/functions/bots/request-web-view-button/): `bots.RequestedButton`
- [`bots.resetBotCommands()`](/reference/telegram/functions/bots/reset-bot-commands/): `Bool`
- [`bots.sendCustomRequest()`](/reference/telegram/functions/bots/send-custom-request/): `DataJSON`
- [`bots.setBotBroadcastDefaultAdminRights()`](/reference/telegram/functions/bots/set-bot-broadcast-default-admin-rights/): `Bool`
- [`bots.setBotCommands()`](/reference/telegram/functions/bots/set-bot-commands/): `Bool`
- [`bots.setBotGroupDefaultAdminRights()`](/reference/telegram/functions/bots/set-bot-group-default-admin-rights/): `Bool`
- [`bots.setBotInfo()`](/reference/telegram/functions/bots/set-bot-info/): `Bool`
- [`bots.setBotMenuButton()`](/reference/telegram/functions/bots/set-bot-menu-button/): `Bool`
- [`bots.setBotSettings()`](/reference/telegram/functions/bots/set-bot-settings/): `User`
- [`bots.setCustomVerification()`](/reference/telegram/functions/bots/set-custom-verification/): `Bool`
- [`bots.setJoinChatResults()`](/reference/telegram/functions/bots/set-join-chat-results/): `Bool`
- [`bots.toggleUserEmojiStatusPermission()`](/reference/telegram/functions/bots/toggle-user-emoji-status-permission/): `Bool`
- [`bots.toggleUsername()`](/reference/telegram/functions/bots/toggle-username/): `Bool`
- [`bots.updateStarRefProgram()`](/reference/telegram/functions/bots/update-star-ref-program/): `StarRefProgram`
- [`bots.updateUserEmojiStatus()`](/reference/telegram/functions/bots/update-user-emoji-status/): `Bool`

## channels

Open [`channels`](/reference/telegram/functions/channels/) on its own (59 functions).

- [`channels.checkSearchPostsFlood()`](/reference/telegram/functions/channels/check-search-posts-flood/): `SearchPostsFlood`
- [`channels.checkUsername()`](/reference/telegram/functions/channels/check-username/): `Bool`
- [`channels.convertToGigagroup()`](/reference/telegram/functions/channels/convert-to-gigagroup/): `Updates`
- [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/): `Updates`
- [`channels.deactivateAllUsernames()`](/reference/telegram/functions/channels/deactivate-all-usernames/): `Bool`
- [`channels.deleteChannel()`](/reference/telegram/functions/channels/delete-channel/): `Updates`
- [`channels.deleteHistory()`](/reference/telegram/functions/channels/delete-history/): `Updates`
- [`channels.deleteMessages()`](/reference/telegram/functions/channels/delete-messages/): `messages.AffectedMessages`
- [`channels.deleteParticipantHistory()`](/reference/telegram/functions/channels/delete-participant-history/): `messages.AffectedHistory`
- [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/): `Updates`
- [`channels.editBanned()`](/reference/telegram/functions/channels/edit-banned/): `Updates`
- [`channels.editChannelNews()`](/reference/telegram/functions/channels/edit-channel-news/): `Updates`
- [`channels.editLocation()`](/reference/telegram/functions/channels/edit-location/): `Bool`
- [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/): `Updates`
- [`channels.editTitle()`](/reference/telegram/functions/channels/edit-title/): `Updates`
- [`channels.exportMessageLink()`](/reference/telegram/functions/channels/export-message-link/): `ExportedMessageLink`
- [`channels.getAdminLog()`](/reference/telegram/functions/channels/get-admin-log/): `channels.AdminLogResults`
- [`channels.getAdminedPublicChannels()`](/reference/telegram/functions/channels/get-admined-public-channels/): `messages.Chats`
- [`channels.getChannelRecommendations()`](/reference/telegram/functions/channels/get-channel-recommendations/): `messages.Chats`
- [`channels.getChannels()`](/reference/telegram/functions/channels/get-channels/): `messages.Chats`
- [`channels.getFullChannel()`](/reference/telegram/functions/channels/get-full-channel/): `messages.ChatFull`
- [`channels.getGroupsForDiscussion()`](/reference/telegram/functions/channels/get-groups-for-discussion/): `messages.Chats`
- [`channels.getInactiveChannels()`](/reference/telegram/functions/channels/get-inactive-channels/): `messages.InactiveChats`
- [`channels.getLeftChannels()`](/reference/telegram/functions/channels/get-left-channels/): `messages.Chats`
- [`channels.getMessageAuthor()`](/reference/telegram/functions/channels/get-message-author/): `User`
- [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/): `messages.Messages`
- [`channels.getParticipant()`](/reference/telegram/functions/channels/get-participant/): `channels.ChannelParticipant`
- [`channels.getParticipants()`](/reference/telegram/functions/channels/get-participants/): `channels.ChannelParticipants`
- [`channels.getSendAs()`](/reference/telegram/functions/channels/get-send-as/): `channels.SendAsPeers`
- [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/): `messages.InvitedUsers`
- [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/): `messages.ChatInviteJoinResult`
- [`channels.leaveChannel()`](/reference/telegram/functions/channels/leave-channel/): `Updates`
- [`channels.readHistory()`](/reference/telegram/functions/channels/read-history/): `Bool`
- [`channels.readMessageContents()`](/reference/telegram/functions/channels/read-message-contents/): `Bool`
- [`channels.reorderUsernames()`](/reference/telegram/functions/channels/reorder-usernames/): `Bool`
- [`channels.reportAntiSpamFalsePositive()`](/reference/telegram/functions/channels/report-anti-spam-false-positive/): `Bool`
- [`channels.reportSpam()`](/reference/telegram/functions/channels/report-spam/): `Bool`
- [`channels.restrictSponsoredMessages()`](/reference/telegram/functions/channels/restrict-sponsored-messages/): `Updates`
- [`channels.searchPosts()`](/reference/telegram/functions/channels/search-posts/): `messages.Messages`
- [`channels.setBoostsToUnblockRestrictions()`](/reference/telegram/functions/channels/set-boosts-to-unblock-restrictions/): `Updates`
- [`channels.setDiscussionGroup()`](/reference/telegram/functions/channels/set-discussion-group/): `Bool`
- [`channels.setEmojiStickers()`](/reference/telegram/functions/channels/set-emoji-stickers/): `Bool`
- [`channels.setMainProfileTab()`](/reference/telegram/functions/channels/set-main-profile-tab/): `Bool`
- [`channels.setStickers()`](/reference/telegram/functions/channels/set-stickers/): `Bool`
- [`channels.toggleAntiSpam()`](/reference/telegram/functions/channels/toggle-anti-spam/): `Updates`
- [`channels.toggleAutotranslation()`](/reference/telegram/functions/channels/toggle-autotranslation/): `Updates`
- [`channels.toggleForum()`](/reference/telegram/functions/channels/toggle-forum/): `Updates`
- [`channels.toggleJoinRequest()`](/reference/telegram/functions/channels/toggle-join-request/): `Updates`
- [`channels.toggleJoinToSend()`](/reference/telegram/functions/channels/toggle-join-to-send/): `Updates`
- [`channels.toggleParticipantsHidden()`](/reference/telegram/functions/channels/toggle-participants-hidden/): `Updates`
- [`channels.togglePreHistoryHidden()`](/reference/telegram/functions/channels/toggle-pre-history-hidden/): `Updates`
- [`channels.toggleSignatures()`](/reference/telegram/functions/channels/toggle-signatures/): `Updates`
- [`channels.toggleSlowMode()`](/reference/telegram/functions/channels/toggle-slow-mode/): `Updates`
- [`channels.toggleUsername()`](/reference/telegram/functions/channels/toggle-username/): `Bool`
- [`channels.toggleViewForumAsMessages()`](/reference/telegram/functions/channels/toggle-view-forum-as-messages/): `Updates`
- [`channels.updateColor()`](/reference/telegram/functions/channels/update-color/): `Updates`
- [`channels.updateEmojiStatus()`](/reference/telegram/functions/channels/update-emoji-status/): `Updates`
- [`channels.updatePaidMessagesPrice()`](/reference/telegram/functions/channels/update-paid-messages-price/): `Updates`
- [`channels.updateUsername()`](/reference/telegram/functions/channels/update-username/): `Bool`

## chatlists

Open [`chatlists`](/reference/telegram/functions/chatlists/) on its own (11 functions).

- [`chatlists.checkChatlistInvite()`](/reference/telegram/functions/chatlists/check-chatlist-invite/): `chatlists.ChatlistInvite`
- [`chatlists.deleteExportedInvite()`](/reference/telegram/functions/chatlists/delete-exported-invite/): `Bool`
- [`chatlists.editExportedInvite()`](/reference/telegram/functions/chatlists/edit-exported-invite/): `ExportedChatlistInvite`
- [`chatlists.exportChatlistInvite()`](/reference/telegram/functions/chatlists/export-chatlist-invite/): `chatlists.ExportedChatlistInvite`
- [`chatlists.getChatlistUpdates()`](/reference/telegram/functions/chatlists/get-chatlist-updates/): `chatlists.ChatlistUpdates`
- [`chatlists.getExportedInvites()`](/reference/telegram/functions/chatlists/get-exported-invites/): `chatlists.ExportedInvites`
- [`chatlists.getLeaveChatlistSuggestions()`](/reference/telegram/functions/chatlists/get-leave-chatlist-suggestions/): `Vector<Peer>`
- [`chatlists.hideChatlistUpdates()`](/reference/telegram/functions/chatlists/hide-chatlist-updates/): `Bool`
- [`chatlists.joinChatlistInvite()`](/reference/telegram/functions/chatlists/join-chatlist-invite/): `Updates`
- [`chatlists.joinChatlistUpdates()`](/reference/telegram/functions/chatlists/join-chatlist-updates/): `Updates`
- [`chatlists.leaveChatlist()`](/reference/telegram/functions/chatlists/leave-chatlist/): `Updates`

## communities

Open [`communities`](/reference/telegram/functions/communities/) on its own (9 functions).

- [`communities.create()`](/reference/telegram/functions/communities/create/): `Updates`
- [`communities.getJoinedCommunities()`](/reference/telegram/functions/communities/get-joined-communities/): `messages.Chats`
- [`communities.getParticipantJoinedChats()`](/reference/telegram/functions/communities/get-participant-joined-chats/): `communities.ParticipantJoinedChats`
- [`communities.getPeerLinkRequests()`](/reference/telegram/functions/communities/get-peer-link-requests/): `communities.PeerLinkRequests`
- [`communities.toggleAllPeerLinkRequestApproval()`](/reference/telegram/functions/communities/toggle-all-peer-link-request-approval/): `Bool`
- [`communities.toggleCommunityCollapsedInDialogs()`](/reference/telegram/functions/communities/toggle-community-collapsed-in-dialogs/): `Updates`
- [`communities.toggleParticipantBanned()`](/reference/telegram/functions/communities/toggle-participant-banned/): `Bool`
- [`communities.togglePeerLink()`](/reference/telegram/functions/communities/toggle-peer-link/): `Bool`
- [`communities.togglePeerLinkRequestApproval()`](/reference/telegram/functions/communities/toggle-peer-link-request-approval/): `Bool`

## contacts

Open [`contacts`](/reference/telegram/functions/contacts/) on its own (30 functions).

- [`contacts.acceptContact()`](/reference/telegram/functions/contacts/accept-contact/): `Updates`
- [`contacts.addContact()`](/reference/telegram/functions/contacts/add-contact/): `Updates`
- [`contacts.block()`](/reference/telegram/functions/contacts/block/): `Bool`
- [`contacts.blockFromReplies()`](/reference/telegram/functions/contacts/block-from-replies/): `Updates`
- [`contacts.deleteByPhones()`](/reference/telegram/functions/contacts/delete-by-phones/): `Bool`
- [`contacts.deleteContacts()`](/reference/telegram/functions/contacts/delete-contacts/): `Updates`
- [`contacts.editCloseFriends()`](/reference/telegram/functions/contacts/edit-close-friends/): `Bool`
- [`contacts.exportContactToken()`](/reference/telegram/functions/contacts/export-contact-token/): `ExportedContactToken`
- [`contacts.exportNoPaidMessagesToken()`](/reference/telegram/functions/contacts/export-no-paid-messages-token/): `ExportedNoPaidMessagesToken`
- [`contacts.getBirthdays()`](/reference/telegram/functions/contacts/get-birthdays/): `contacts.ContactBirthdays`
- [`contacts.getBlocked()`](/reference/telegram/functions/contacts/get-blocked/): `contacts.Blocked`
- [`contacts.getContactIDs()`](/reference/telegram/functions/contacts/get-contact-ids/): `Vector<int>`
- [`contacts.getContacts()`](/reference/telegram/functions/contacts/get-contacts/): `contacts.Contacts`
- [`contacts.getLocated()`](/reference/telegram/functions/contacts/get-located/): `Updates`
- [`contacts.getSaved()`](/reference/telegram/functions/contacts/get-saved/): `Vector<SavedContact>`
- [`contacts.getSponsoredPeers()`](/reference/telegram/functions/contacts/get-sponsored-peers/): `contacts.SponsoredPeers`
- [`contacts.getStatuses()`](/reference/telegram/functions/contacts/get-statuses/): `Vector<ContactStatus>`
- [`contacts.getTopPeers()`](/reference/telegram/functions/contacts/get-top-peers/): `contacts.TopPeers`
- [`contacts.importContactToken()`](/reference/telegram/functions/contacts/import-contact-token/): `User`
- [`contacts.importContacts()`](/reference/telegram/functions/contacts/import-contacts/): `contacts.ImportedContacts`
- [`contacts.importNoPaidMessagesToken()`](/reference/telegram/functions/contacts/import-no-paid-messages-token/): `User`
- [`contacts.resetSaved()`](/reference/telegram/functions/contacts/reset-saved/): `Bool`
- [`contacts.resetTopPeerRating()`](/reference/telegram/functions/contacts/reset-top-peer-rating/): `Bool`
- [`contacts.resolvePhone()`](/reference/telegram/functions/contacts/resolve-phone/): `contacts.ResolvedPeer`
- [`contacts.resolveUsername()`](/reference/telegram/functions/contacts/resolve-username/): `contacts.ResolvedPeer`
- [`contacts.search()`](/reference/telegram/functions/contacts/search/): `contacts.Found`
- [`contacts.setBlocked()`](/reference/telegram/functions/contacts/set-blocked/): `Bool`
- [`contacts.toggleTopPeers()`](/reference/telegram/functions/contacts/toggle-top-peers/): `Bool`
- [`contacts.unblock()`](/reference/telegram/functions/contacts/unblock/): `Bool`
- [`contacts.updateContactNote()`](/reference/telegram/functions/contacts/update-contact-note/): `Bool`

## ephemeral

Open [`ephemeral`](/reference/telegram/functions/ephemeral/) on its own (8 functions).

- [`ephemeral.deleteAllWelcomeMessages()`](/reference/telegram/functions/ephemeral/delete-all-welcome-messages/): `Bool`
- [`ephemeral.deleteMessage()`](/reference/telegram/functions/ephemeral/delete-message/): `Bool`
- [`ephemeral.deleteWelcomeMessage()`](/reference/telegram/functions/ephemeral/delete-welcome-message/): `Bool`
- [`ephemeral.editMessage()`](/reference/telegram/functions/ephemeral/edit-message/): `Updates`
- [`ephemeral.getCallbackAnswer()`](/reference/telegram/functions/ephemeral/get-callback-answer/): `messages.BotCallbackAnswer`
- [`ephemeral.getWelcomeMessages()`](/reference/telegram/functions/ephemeral/get-welcome-messages/): `ephemeral.WelcomeMessages`
- [`ephemeral.reportMessage()`](/reference/telegram/functions/ephemeral/report-message/): `ReportResult`
- [`ephemeral.sendMessage()`](/reference/telegram/functions/ephemeral/send-message/): `Updates`

## feed

Open [`feed`](/reference/telegram/functions/feed/) on its own (15 functions).

- [`feed.dislikePost()`](/reference/telegram/functions/feed/dislike-post/): `Bool`
- [`feed.getFeed()`](/reference/telegram/functions/feed/get-feed/): `feed.FeedMessages`
- [`feed.getForYou()`](/reference/telegram/functions/feed/get-for-you/): `feed.ForYouFeed`
- [`feed.getHiddenChannels()`](/reference/telegram/functions/feed/get-hidden-channels/): `feed.HiddenChannels`
- [`feed.getInterestCategories()`](/reference/telegram/functions/feed/get-interest-categories/): `feed.InterestCategories`
- [`feed.getSettings()`](/reference/telegram/functions/feed/get-settings/): `FeedSettings`
- [`feed.getSponsoredMessages()`](/reference/telegram/functions/feed/get-sponsored-messages/): `messages.SponsoredMessages`
- [`feed.likePost()`](/reference/telegram/functions/feed/like-post/): `Bool`
- [`feed.readFeed()`](/reference/telegram/functions/feed/read-feed/): `Updates`
- [`feed.setChannelHidden()`](/reference/telegram/functions/feed/set-channel-hidden/): `Bool`
- [`feed.setExpandedView()`](/reference/telegram/functions/feed/set-expanded-view/): `FeedSettings`
- [`feed.setForYouSettings()`](/reference/telegram/functions/feed/set-for-you-settings/): `FeedSettings`
- [`feed.setInterestCategories()`](/reference/telegram/functions/feed/set-interest-categories/): `Bool`
- [`feed.setSelectedTab()`](/reference/telegram/functions/feed/set-selected-tab/): `FeedSettings`
- [`feed.translatePosts()`](/reference/telegram/functions/feed/translate-posts/): `messages.TranslatedText`

## folders

Open [`folders`](/reference/telegram/functions/folders/) on its own (1 functions).

- [`folders.editPeerFolders()`](/reference/telegram/functions/folders/edit-peer-folders/): `Updates`

## fragment

Open [`fragment`](/reference/telegram/functions/fragment/) on its own (1 functions).

- [`fragment.getCollectibleInfo()`](/reference/telegram/functions/fragment/get-collectible-info/): `fragment.CollectibleInfo`

## help

Open [`help`](/reference/telegram/functions/help/) on its own (25 functions).

- [`help.acceptTermsOfService()`](/reference/telegram/functions/help/accept-terms-of-service/): `Bool`
- [`help.dismissSuggestion()`](/reference/telegram/functions/help/dismiss-suggestion/): `Bool`
- [`help.editUserInfo()`](/reference/telegram/functions/help/edit-user-info/): `help.UserInfo`
- [`help.getAppConfig()`](/reference/telegram/functions/help/get-app-config/): `help.AppConfig`
- [`help.getAppUpdate()`](/reference/telegram/functions/help/get-app-update/): `help.AppUpdate`
- [`help.getCdnConfig()`](/reference/telegram/functions/help/get-cdn-config/): `CdnConfig`
- [`help.getConfig()`](/reference/telegram/functions/help/get-config/): `Config`
- [`help.getCountriesList()`](/reference/telegram/functions/help/get-countries-list/): `help.CountriesList`
- [`help.getDeepLinkInfo()`](/reference/telegram/functions/help/get-deep-link-info/): `help.DeepLinkInfo`
- [`help.getInviteText()`](/reference/telegram/functions/help/get-invite-text/): `help.InviteText`
- [`help.getNearestDc()`](/reference/telegram/functions/help/get-nearest-dc/): `NearestDc`
- [`help.getPassportConfig()`](/reference/telegram/functions/help/get-passport-config/): `help.PassportConfig`
- [`help.getPeerColors()`](/reference/telegram/functions/help/get-peer-colors/): `help.PeerColors`
- [`help.getPeerProfileColors()`](/reference/telegram/functions/help/get-peer-profile-colors/): `help.PeerColors`
- [`help.getPremiumPromo()`](/reference/telegram/functions/help/get-premium-promo/): `help.PremiumPromo`
- [`help.getPromoData()`](/reference/telegram/functions/help/get-promo-data/): `help.PromoData`
- [`help.getRecentMeUrls()`](/reference/telegram/functions/help/get-recent-me-urls/): `help.RecentMeUrls`
- [`help.getSupport()`](/reference/telegram/functions/help/get-support/): `help.Support`
- [`help.getSupportName()`](/reference/telegram/functions/help/get-support-name/): `help.SupportName`
- [`help.getTermsOfServiceUpdate()`](/reference/telegram/functions/help/get-terms-of-service-update/): `help.TermsOfServiceUpdate`
- [`help.getTimezonesList()`](/reference/telegram/functions/help/get-timezones-list/): `help.TimezonesList`
- [`help.getUserInfo()`](/reference/telegram/functions/help/get-user-info/): `help.UserInfo`
- [`help.hidePromoData()`](/reference/telegram/functions/help/hide-promo-data/): `Bool`
- [`help.saveAppLog()`](/reference/telegram/functions/help/save-app-log/): `Bool`
- [`help.setBotUpdatesStatus()`](/reference/telegram/functions/help/set-bot-updates-status/): `Bool`

## langpack

Open [`langpack`](/reference/telegram/functions/langpack/) on its own (5 functions).

- [`langpack.getDifference()`](/reference/telegram/functions/langpack/get-difference/): `LangPackDifference`
- [`langpack.getLangPack()`](/reference/telegram/functions/langpack/get-lang-pack/): `LangPackDifference`
- [`langpack.getLanguage()`](/reference/telegram/functions/langpack/get-language/): `LangPackLanguage`
- [`langpack.getLanguages()`](/reference/telegram/functions/langpack/get-languages/): `Vector<LangPackLanguage>`
- [`langpack.getStrings()`](/reference/telegram/functions/langpack/get-strings/): `Vector<LangPackString>`

## messages

Open [`messages`](/reference/telegram/functions/messages/) on its own (274 functions).

- [`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/): `EncryptedChat`
- [`messages.acceptUrlAuth()`](/reference/telegram/functions/messages/accept-url-auth/): `UrlAuthResult`
- [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/): `messages.InvitedUsers`
- [`messages.addPollAnswer()`](/reference/telegram/functions/messages/add-poll-answer/): `Updates`
- [`messages.appendTodoList()`](/reference/telegram/functions/messages/append-todo-list/): `Updates`
- [`messages.checkChatInvite()`](/reference/telegram/functions/messages/check-chat-invite/): `ChatInvite`
- [`messages.checkHistoryImport()`](/reference/telegram/functions/messages/check-history-import/): `messages.HistoryImportParsed`
- [`messages.checkHistoryImportPeer()`](/reference/telegram/functions/messages/check-history-import-peer/): `messages.CheckedHistoryImportPeer`
- [`messages.checkQuickReplyShortcut()`](/reference/telegram/functions/messages/check-quick-reply-shortcut/): `Bool`
- [`messages.checkUrlAuthMatchCode()`](/reference/telegram/functions/messages/check-url-auth-match-code/): `Bool`
- [`messages.clearAllDrafts()`](/reference/telegram/functions/messages/clear-all-drafts/): `Bool`
- [`messages.clearRecentReactions()`](/reference/telegram/functions/messages/clear-recent-reactions/): `Bool`
- [`messages.clearRecentStickers()`](/reference/telegram/functions/messages/clear-recent-stickers/): `Bool`
- [`messages.clickSponsoredMessage()`](/reference/telegram/functions/messages/click-sponsored-message/): `Bool`
- [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/): `messages.ComposedMessageWithAI`
- [`messages.composeRichMessageWithAI()`](/reference/telegram/functions/messages/compose-rich-message-with-ai/): `messages.ComposedRichMessageWithAI`
- [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/): `messages.InvitedUsers`
- [`messages.createForumTopic()`](/reference/telegram/functions/messages/create-forum-topic/): `Updates`
- [`messages.declineUrlAuth()`](/reference/telegram/functions/messages/decline-url-auth/): `Bool`
- [`messages.deleteChat()`](/reference/telegram/functions/messages/delete-chat/): `Bool`
- [`messages.deleteChatUser()`](/reference/telegram/functions/messages/delete-chat-user/): `Updates`
- [`messages.deleteExportedChatInvite()`](/reference/telegram/functions/messages/delete-exported-chat-invite/): `Bool`
- [`messages.deleteFactCheck()`](/reference/telegram/functions/messages/delete-fact-check/): `Updates`
- [`messages.deleteHistory()`](/reference/telegram/functions/messages/delete-history/): `messages.AffectedHistory`
- [`messages.deleteMessages()`](/reference/telegram/functions/messages/delete-messages/): `messages.AffectedMessages`
- [`messages.deleteParticipantReaction()`](/reference/telegram/functions/messages/delete-participant-reaction/): `Updates`
- [`messages.deleteParticipantReactions()`](/reference/telegram/functions/messages/delete-participant-reactions/): `Bool`
- [`messages.deletePhoneCallHistory()`](/reference/telegram/functions/messages/delete-phone-call-history/): `messages.AffectedFoundMessages`
- [`messages.deletePollAnswer()`](/reference/telegram/functions/messages/delete-poll-answer/): `Updates`
- [`messages.deleteQuickReplyMessages()`](/reference/telegram/functions/messages/delete-quick-reply-messages/): `Updates`
- [`messages.deleteQuickReplyShortcut()`](/reference/telegram/functions/messages/delete-quick-reply-shortcut/): `Bool`
- [`messages.deleteRevokedExportedChatInvites()`](/reference/telegram/functions/messages/delete-revoked-exported-chat-invites/): `Bool`
- [`messages.deleteSavedHistory()`](/reference/telegram/functions/messages/delete-saved-history/): `messages.AffectedHistory`
- [`messages.deleteScheduledMessages()`](/reference/telegram/functions/messages/delete-scheduled-messages/): `Updates`
- [`messages.deleteTopicHistory()`](/reference/telegram/functions/messages/delete-topic-history/): `messages.AffectedHistory`
- [`messages.discardEncryption()`](/reference/telegram/functions/messages/discard-encryption/): `Bool`
- [`messages.editChatAbout()`](/reference/telegram/functions/messages/edit-chat-about/): `Bool`
- [`messages.editChatAdmin()`](/reference/telegram/functions/messages/edit-chat-admin/): `Bool`
- [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/): `Updates`
- [`messages.editChatDefaultBannedRights()`](/reference/telegram/functions/messages/edit-chat-default-banned-rights/): `Updates`
- [`messages.editChatParticipantRank()`](/reference/telegram/functions/messages/edit-chat-participant-rank/): `Updates`
- [`messages.editChatPhoto()`](/reference/telegram/functions/messages/edit-chat-photo/): `Updates`
- [`messages.editChatTitle()`](/reference/telegram/functions/messages/edit-chat-title/): `Updates`
- [`messages.editExportedChatInvite()`](/reference/telegram/functions/messages/edit-exported-chat-invite/): `messages.ExportedChatInvite`
- [`messages.editFactCheck()`](/reference/telegram/functions/messages/edit-fact-check/): `Updates`
- [`messages.editForumTopic()`](/reference/telegram/functions/messages/edit-forum-topic/): `Updates`
- [`messages.editInlineBotMessage()`](/reference/telegram/functions/messages/edit-inline-bot-message/): `Bool`
- [`messages.editInlineBotMessageWidgetData()`](/reference/telegram/functions/messages/edit-inline-bot-message-widget-data/): `Bool`
- [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/): `Updates`
- [`messages.editMessageWidgetData()`](/reference/telegram/functions/messages/edit-message-widget-data/): `Updates`
- [`messages.editQuickReplyShortcut()`](/reference/telegram/functions/messages/edit-quick-reply-shortcut/): `Bool`
- [`messages.editWidgetData()`](/reference/telegram/functions/messages/edit-widget-data/): `Bool`
- [`messages.exportChatInvite()`](/reference/telegram/functions/messages/export-chat-invite/): `ExportedChatInvite`
- [`messages.faveSticker()`](/reference/telegram/functions/messages/fave-sticker/): `Bool`
- [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/): `Updates`
- [`messages.getAdminsWithInvites()`](/reference/telegram/functions/messages/get-admins-with-invites/): `messages.ChatAdminsWithInvites`
- [`messages.getAllDrafts()`](/reference/telegram/functions/messages/get-all-drafts/): `Updates`
- [`messages.getAllStickers()`](/reference/telegram/functions/messages/get-all-stickers/): `messages.AllStickers`
- [`messages.getArchivedStickers()`](/reference/telegram/functions/messages/get-archived-stickers/): `messages.ArchivedStickers`
- [`messages.getAttachMenuBot()`](/reference/telegram/functions/messages/get-attach-menu-bot/): `AttachMenuBotsBot`
- [`messages.getAttachMenuBots()`](/reference/telegram/functions/messages/get-attach-menu-bots/): `AttachMenuBots`
- [`messages.getAttachedStickers()`](/reference/telegram/functions/messages/get-attached-stickers/): `Vector<StickerSetCovered>`
- [`messages.getAvailableEffects()`](/reference/telegram/functions/messages/get-available-effects/): `messages.AvailableEffects`
- [`messages.getAvailableReactions()`](/reference/telegram/functions/messages/get-available-reactions/): `messages.AvailableReactions`
- [`messages.getBotApp()`](/reference/telegram/functions/messages/get-bot-app/): `messages.BotApp`
- [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/): `messages.BotCallbackAnswer`
- [`messages.getBotWidgetQueryAnswer()`](/reference/telegram/functions/messages/get-bot-widget-query-answer/): `messages.BotWidgetQueryAnswer`
- [`messages.getChatInviteImporters()`](/reference/telegram/functions/messages/get-chat-invite-importers/): `messages.ChatInviteImporters`
- [`messages.getChats()`](/reference/telegram/functions/messages/get-chats/): `messages.Chats`
- [`messages.getCommonChats()`](/reference/telegram/functions/messages/get-common-chats/): `messages.Chats`
- [`messages.getCustomEmojiDocuments()`](/reference/telegram/functions/messages/get-custom-emoji-documents/): `Vector<Document>`
- [`messages.getDefaultHistoryTTL()`](/reference/telegram/functions/messages/get-default-history-ttl/): `DefaultHistoryTTL`
- [`messages.getDefaultTagReactions()`](/reference/telegram/functions/messages/get-default-tag-reactions/): `messages.Reactions`
- [`messages.getDhConfig()`](/reference/telegram/functions/messages/get-dh-config/): `messages.DhConfig`
- [`messages.getDialogFilters()`](/reference/telegram/functions/messages/get-dialog-filters/): `messages.DialogFilters`
- [`messages.getDialogUnreadMarks()`](/reference/telegram/functions/messages/get-dialog-unread-marks/): `Vector<DialogPeer>`
- [`messages.getDialogs()`](/reference/telegram/functions/messages/get-dialogs/): `messages.Dialogs`
- [`messages.getDiscussionMessage()`](/reference/telegram/functions/messages/get-discussion-message/): `messages.DiscussionMessage`
- [`messages.getDocumentByHash()`](/reference/telegram/functions/messages/get-document-by-hash/): `Document`
- [`messages.getEmojiGameInfo()`](/reference/telegram/functions/messages/get-emoji-game-info/): `messages.EmojiGameInfo`
- [`messages.getEmojiGroups()`](/reference/telegram/functions/messages/get-emoji-groups/): `messages.EmojiGroups`
- [`messages.getEmojiKeywords()`](/reference/telegram/functions/messages/get-emoji-keywords/): `EmojiKeywordsDifference`
- [`messages.getEmojiKeywordsDifference()`](/reference/telegram/functions/messages/get-emoji-keywords-difference/): `EmojiKeywordsDifference`
- [`messages.getEmojiKeywordsLanguages()`](/reference/telegram/functions/messages/get-emoji-keywords-languages/): `Vector<EmojiLanguage>`
- [`messages.getEmojiProfilePhotoGroups()`](/reference/telegram/functions/messages/get-emoji-profile-photo-groups/): `messages.EmojiGroups`
- [`messages.getEmojiStatusGroups()`](/reference/telegram/functions/messages/get-emoji-status-groups/): `messages.EmojiGroups`
- [`messages.getEmojiStickerGroups()`](/reference/telegram/functions/messages/get-emoji-sticker-groups/): `messages.EmojiGroups`
- [`messages.getEmojiStickers()`](/reference/telegram/functions/messages/get-emoji-stickers/): `messages.AllStickers`
- [`messages.getEmojiURL()`](/reference/telegram/functions/messages/get-emoji-url/): `EmojiURL`
- [`messages.getExportedChatInvite()`](/reference/telegram/functions/messages/get-exported-chat-invite/): `messages.ExportedChatInvite`
- [`messages.getExportedChatInvites()`](/reference/telegram/functions/messages/get-exported-chat-invites/): `messages.ExportedChatInvites`
- [`messages.getExtendedMedia()`](/reference/telegram/functions/messages/get-extended-media/): `Updates`
- [`messages.getFactCheck()`](/reference/telegram/functions/messages/get-fact-check/): `Vector<FactCheck>`
- [`messages.getFavedStickers()`](/reference/telegram/functions/messages/get-faved-stickers/): `messages.FavedStickers`
- [`messages.getFeaturedEmojiStickers()`](/reference/telegram/functions/messages/get-featured-emoji-stickers/): `messages.FeaturedStickers`
- [`messages.getFeaturedStickers()`](/reference/telegram/functions/messages/get-featured-stickers/): `messages.FeaturedStickers`
- [`messages.getForumTopics()`](/reference/telegram/functions/messages/get-forum-topics/): `messages.ForumTopics`
- [`messages.getForumTopicsByID()`](/reference/telegram/functions/messages/get-forum-topics-by-id/): `messages.ForumTopics`
- [`messages.getFullChat()`](/reference/telegram/functions/messages/get-full-chat/): `messages.ChatFull`
- [`messages.getFutureChatCreatorAfterLeave()`](/reference/telegram/functions/messages/get-future-chat-creator-after-leave/): `User`
- [`messages.getGameHighScores()`](/reference/telegram/functions/messages/get-game-high-scores/): `messages.HighScores`
- [`messages.getHistory()`](/reference/telegram/functions/messages/get-history/): `messages.Messages`
- [`messages.getInlineBotResults()`](/reference/telegram/functions/messages/get-inline-bot-results/): `messages.BotResults`
- [`messages.getInlineGameHighScores()`](/reference/telegram/functions/messages/get-inline-game-high-scores/): `messages.HighScores`
- [`messages.getMaskStickers()`](/reference/telegram/functions/messages/get-mask-stickers/): `messages.AllStickers`
- [`messages.getMessageEditData()`](/reference/telegram/functions/messages/get-message-edit-data/): `messages.MessageEditData`
- [`messages.getMessageReactionsList()`](/reference/telegram/functions/messages/get-message-reactions-list/): `messages.MessageReactionsList`
- [`messages.getMessageReadParticipants()`](/reference/telegram/functions/messages/get-message-read-participants/): `Vector<ReadParticipantDate>`
- [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/): `messages.Messages`
- [`messages.getMessagesReactions()`](/reference/telegram/functions/messages/get-messages-reactions/): `Updates`
- [`messages.getMessagesViews()`](/reference/telegram/functions/messages/get-messages-views/): `messages.MessageViews`
- [`messages.getMyStickers()`](/reference/telegram/functions/messages/get-my-stickers/): `messages.MyStickers`
- [`messages.getOldFeaturedStickers()`](/reference/telegram/functions/messages/get-old-featured-stickers/): `messages.FeaturedStickers`
- [`messages.getOnlines()`](/reference/telegram/functions/messages/get-onlines/): `ChatOnlines`
- [`messages.getOutboxReadDate()`](/reference/telegram/functions/messages/get-outbox-read-date/): `OutboxReadDate`
- [`messages.getPaidReactionPrivacy()`](/reference/telegram/functions/messages/get-paid-reaction-privacy/): `Updates`
- [`messages.getPeerDialogs()`](/reference/telegram/functions/messages/get-peer-dialogs/): `messages.PeerDialogs`
- [`messages.getPeerSettings()`](/reference/telegram/functions/messages/get-peer-settings/): `messages.PeerSettings`
- [`messages.getPersonalChannelHistory()`](/reference/telegram/functions/messages/get-personal-channel-history/): `messages.Messages`
- [`messages.getPinnedDialogs()`](/reference/telegram/functions/messages/get-pinned-dialogs/): `messages.PeerDialogs`
- [`messages.getPinnedSavedDialogs()`](/reference/telegram/functions/messages/get-pinned-saved-dialogs/): `messages.SavedDialogs`
- [`messages.getPollResults()`](/reference/telegram/functions/messages/get-poll-results/): `Updates`
- [`messages.getPollVotes()`](/reference/telegram/functions/messages/get-poll-votes/): `messages.VotesList`
- [`messages.getPreparedInlineMessage()`](/reference/telegram/functions/messages/get-prepared-inline-message/): `messages.PreparedInlineMessage`
- [`messages.getQuickReplies()`](/reference/telegram/functions/messages/get-quick-replies/): `messages.QuickReplies`
- [`messages.getQuickReplyMessages()`](/reference/telegram/functions/messages/get-quick-reply-messages/): `messages.Messages`
- [`messages.getRecentLocations()`](/reference/telegram/functions/messages/get-recent-locations/): `messages.Messages`
- [`messages.getRecentReactions()`](/reference/telegram/functions/messages/get-recent-reactions/): `messages.Reactions`
- [`messages.getRecentStickers()`](/reference/telegram/functions/messages/get-recent-stickers/): `messages.RecentStickers`
- [`messages.getReplies()`](/reference/telegram/functions/messages/get-replies/): `messages.Messages`
- [`messages.getRichMessage()`](/reference/telegram/functions/messages/get-rich-message/): `messages.Messages`
- [`messages.getSavedDialogs()`](/reference/telegram/functions/messages/get-saved-dialogs/): `messages.SavedDialogs`
- [`messages.getSavedDialogsByID()`](/reference/telegram/functions/messages/get-saved-dialogs-by-id/): `messages.SavedDialogs`
- [`messages.getSavedGifs()`](/reference/telegram/functions/messages/get-saved-gifs/): `messages.SavedGifs`
- [`messages.getSavedHistory()`](/reference/telegram/functions/messages/get-saved-history/): `messages.Messages`
- [`messages.getSavedReactionTags()`](/reference/telegram/functions/messages/get-saved-reaction-tags/): `messages.SavedReactionTags`
- [`messages.getScheduledHistory()`](/reference/telegram/functions/messages/get-scheduled-history/): `messages.Messages`
- [`messages.getScheduledMessages()`](/reference/telegram/functions/messages/get-scheduled-messages/): `messages.Messages`
- [`messages.getSearchCounters()`](/reference/telegram/functions/messages/get-search-counters/): `Vector<messages.SearchCounter>`
- [`messages.getSearchResultsCalendar()`](/reference/telegram/functions/messages/get-search-results-calendar/): `messages.SearchResultsCalendar`
- [`messages.getSearchResultsPositions()`](/reference/telegram/functions/messages/get-search-results-positions/): `messages.SearchResultsPositions`
- [`messages.getShareThemeBackdrops()`](/reference/telegram/functions/messages/get-share-theme-backdrops/): `ShareThemeBackdrops`
- [`messages.getSplitRanges()`](/reference/telegram/functions/messages/get-split-ranges/): `Vector<MessageRange>`
- [`messages.getSponsoredMessages()`](/reference/telegram/functions/messages/get-sponsored-messages/): `messages.SponsoredMessages`
- [`messages.getStickerSet()`](/reference/telegram/functions/messages/get-sticker-set/): `messages.StickerSet`
- [`messages.getStickers()`](/reference/telegram/functions/messages/get-stickers/): `messages.Stickers`
- [`messages.getSuggestedDialogFilters()`](/reference/telegram/functions/messages/get-suggested-dialog-filters/): `Vector<DialogFilterSuggested>`
- [`messages.getTopReactions()`](/reference/telegram/functions/messages/get-top-reactions/): `messages.Reactions`
- [`messages.getTranscriptionLangs()`](/reference/telegram/functions/messages/get-transcription-langs/): `Vector<string>`
- [`messages.getTranscriptionModels()`](/reference/telegram/functions/messages/get-transcription-models/): `Vector<TranscriptionModel>`
- [`messages.getUnreadMentions()`](/reference/telegram/functions/messages/get-unread-mentions/): `messages.Messages`
- [`messages.getUnreadPollVotes()`](/reference/telegram/functions/messages/get-unread-poll-votes/): `messages.Messages`
- [`messages.getUnreadReactions()`](/reference/telegram/functions/messages/get-unread-reactions/): `messages.Messages`
- [`messages.getVoipModels()`](/reference/telegram/functions/messages/get-voip-models/): `Vector<VoipModel>`
- [`messages.getWebPage()`](/reference/telegram/functions/messages/get-web-page/): `messages.WebPage`
- [`messages.getWebPagePreview()`](/reference/telegram/functions/messages/get-web-page-preview/): `messages.WebPagePreview`
- [`messages.getWidgetPublicData()`](/reference/telegram/functions/messages/get-widget-public-data/): `messages.WidgetPublicData`
- [`messages.hideAllChatJoinRequests()`](/reference/telegram/functions/messages/hide-all-chat-join-requests/): `Updates`
- [`messages.hideChatJoinRequest()`](/reference/telegram/functions/messages/hide-chat-join-request/): `Updates`
- [`messages.hidePeerSettingsBar()`](/reference/telegram/functions/messages/hide-peer-settings-bar/): `Bool`
- [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/): `messages.ChatInviteJoinResult`
- [`messages.initHistoryImport()`](/reference/telegram/functions/messages/init-history-import/): `messages.HistoryImport`
- [`messages.installStickerSet()`](/reference/telegram/functions/messages/install-sticker-set/): `messages.StickerSetInstallResult`
- [`messages.inviteUsersToBot()`](/reference/telegram/functions/messages/invite-users-to-bot/): `Bool`
- [`messages.markDialogUnread()`](/reference/telegram/functions/messages/mark-dialog-unread/): `Bool`
- [`messages.migrateChat()`](/reference/telegram/functions/messages/migrate-chat/): `Updates`
- [`messages.prolongWebView()`](/reference/telegram/functions/messages/prolong-web-view/): `Bool`
- [`messages.rateTranscribedAudio()`](/reference/telegram/functions/messages/rate-transcribed-audio/): `Bool`
- [`messages.readDiscussion()`](/reference/telegram/functions/messages/read-discussion/): `Bool`
- [`messages.readEncryptedHistory()`](/reference/telegram/functions/messages/read-encrypted-history/): `Bool`
- [`messages.readFeaturedStickers()`](/reference/telegram/functions/messages/read-featured-stickers/): `Bool`
- [`messages.readHistory()`](/reference/telegram/functions/messages/read-history/): `messages.AffectedMessages`
- [`messages.readMentions()`](/reference/telegram/functions/messages/read-mentions/): `messages.AffectedHistory`
- [`messages.readMessageContents()`](/reference/telegram/functions/messages/read-message-contents/): `messages.AffectedMessages`
- [`messages.readPollVotes()`](/reference/telegram/functions/messages/read-poll-votes/): `messages.AffectedHistory`
- [`messages.readReactions()`](/reference/telegram/functions/messages/read-reactions/): `messages.AffectedHistory`
- [`messages.readSavedHistory()`](/reference/telegram/functions/messages/read-saved-history/): `Bool`
- [`messages.receivedMessages()`](/reference/telegram/functions/messages/received-messages/): `Vector<ReceivedNotifyMessage>`
- [`messages.receivedQueue()`](/reference/telegram/functions/messages/received-queue/): `Vector<long>`
- [`messages.reorderPinnedDialogs()`](/reference/telegram/functions/messages/reorder-pinned-dialogs/): `Bool`
- [`messages.reorderPinnedForumTopics()`](/reference/telegram/functions/messages/reorder-pinned-forum-topics/): `Updates`
- [`messages.reorderPinnedSavedDialogs()`](/reference/telegram/functions/messages/reorder-pinned-saved-dialogs/): `Bool`
- [`messages.reorderQuickReplies()`](/reference/telegram/functions/messages/reorder-quick-replies/): `Bool`
- [`messages.reorderStickerSets()`](/reference/telegram/functions/messages/reorder-sticker-sets/): `Bool`
- [`messages.report()`](/reference/telegram/functions/messages/report/): `ReportResult`
- [`messages.reportEncryptedSpam()`](/reference/telegram/functions/messages/report-encrypted-spam/): `Bool`
- [`messages.reportFeedEvents()`](/reference/telegram/functions/messages/report-feed-events/): `Bool`
- [`messages.reportMessagesDelivery()`](/reference/telegram/functions/messages/report-messages-delivery/): `Bool`
- [`messages.reportMusicListen()`](/reference/telegram/functions/messages/report-music-listen/): `Bool`
- [`messages.reportNotSpam()`](/reference/telegram/functions/messages/report-not-spam/): `Bool`
- [`messages.reportReaction()`](/reference/telegram/functions/messages/report-reaction/): `Bool`
- [`messages.reportReadMetrics()`](/reference/telegram/functions/messages/report-read-metrics/): `Bool`
- [`messages.reportSpam()`](/reference/telegram/functions/messages/report-spam/): `Bool`
- [`messages.reportSponsoredMessage()`](/reference/telegram/functions/messages/report-sponsored-message/): `channels.SponsoredMessageReportResult`
- [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/): `WebViewResult`
- [`messages.requestChatJoinWebView()`](/reference/telegram/functions/messages/request-chat-join-web-view/): `WebViewResult`
- [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/): `EncryptedChat`
- [`messages.requestMainWebView()`](/reference/telegram/functions/messages/request-main-web-view/): `WebViewResult`
- [`messages.requestSimpleWebView()`](/reference/telegram/functions/messages/request-simple-web-view/): `WebViewResult`
- [`messages.requestUrlAuth()`](/reference/telegram/functions/messages/request-url-auth/): `UrlAuthResult`
- [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/): `WebViewResult`
- [`messages.saveDefaultSendAs()`](/reference/telegram/functions/messages/save-default-send-as/): `Bool`
- [`messages.saveDraft()`](/reference/telegram/functions/messages/save-draft/): `Bool`
- [`messages.saveGif()`](/reference/telegram/functions/messages/save-gif/): `Bool`
- [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/): `messages.BotPreparedInlineMessage`
- [`messages.saveRecentSticker()`](/reference/telegram/functions/messages/save-recent-sticker/): `Bool`
- [`messages.search()`](/reference/telegram/functions/messages/search/): `messages.Messages`
- [`messages.searchCustomEmoji()`](/reference/telegram/functions/messages/search-custom-emoji/): `EmojiList`
- [`messages.searchEmojiStickerSets()`](/reference/telegram/functions/messages/search-emoji-sticker-sets/): `messages.FoundStickerSets`
- [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/): `messages.Messages`
- [`messages.searchSentMedia()`](/reference/telegram/functions/messages/search-sent-media/): `messages.Messages`
- [`messages.searchStickerSets()`](/reference/telegram/functions/messages/search-sticker-sets/): `messages.FoundStickerSets`
- [`messages.searchStickers()`](/reference/telegram/functions/messages/search-stickers/): `messages.FoundStickers`
- [`messages.sendBotRequestedPeer()`](/reference/telegram/functions/messages/send-bot-requested-peer/): `Updates`
- [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/): `messages.SentEncryptedMessage`
- [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/): `messages.SentEncryptedMessage`
- [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/): `messages.SentEncryptedMessage`
- [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/): `Updates`
- [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/): `Updates`
- [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/): `Updates`
- [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/): `Updates`
- [`messages.sendPaidReaction()`](/reference/telegram/functions/messages/send-paid-reaction/): `Updates`
- [`messages.sendQuickReplyMessages()`](/reference/telegram/functions/messages/send-quick-reply-messages/): `Updates`
- [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/): `Updates`
- [`messages.sendScheduledMessages()`](/reference/telegram/functions/messages/send-scheduled-messages/): `Updates`
- [`messages.sendScreenshotNotification()`](/reference/telegram/functions/messages/send-screenshot-notification/): `Updates`
- [`messages.sendVote()`](/reference/telegram/functions/messages/send-vote/): `Updates`
- [`messages.sendWebViewData()`](/reference/telegram/functions/messages/send-web-view-data/): `Updates`
- [`messages.sendWebViewResultMessage()`](/reference/telegram/functions/messages/send-web-view-result-message/): `WebViewMessageSent`
- [`messages.setBotCallbackAnswer()`](/reference/telegram/functions/messages/set-bot-callback-answer/): `Bool`
- [`messages.setBotGuestChatResult()`](/reference/telegram/functions/messages/set-bot-guest-chat-result/): `InputBotInlineMessageID`
- [`messages.setBotPrecheckoutResults()`](/reference/telegram/functions/messages/set-bot-precheckout-results/): `Bool`
- [`messages.setBotShippingResults()`](/reference/telegram/functions/messages/set-bot-shipping-results/): `Bool`
- [`messages.setBotWidgetQueryAnswer()`](/reference/telegram/functions/messages/set-bot-widget-query-answer/): `Bool`
- [`messages.setChatAvailableReactions()`](/reference/telegram/functions/messages/set-chat-available-reactions/): `Updates`
- [`messages.setChatTheme()`](/reference/telegram/functions/messages/set-chat-theme/): `Updates`
- [`messages.setChatWallPaper()`](/reference/telegram/functions/messages/set-chat-wall-paper/): `Updates`
- [`messages.setDefaultHistoryTTL()`](/reference/telegram/functions/messages/set-default-history-ttl/): `Bool`
- [`messages.setDefaultReaction()`](/reference/telegram/functions/messages/set-default-reaction/): `Bool`
- [`messages.setEncryptedTyping()`](/reference/telegram/functions/messages/set-encrypted-typing/): `Bool`
- [`messages.setGameScore()`](/reference/telegram/functions/messages/set-game-score/): `Updates`
- [`messages.setHistoryTTL()`](/reference/telegram/functions/messages/set-history-ttl/): `Updates`
- [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/): `Bool`
- [`messages.setInlineGameScore()`](/reference/telegram/functions/messages/set-inline-game-score/): `Bool`
- [`messages.setShareTheme()`](/reference/telegram/functions/messages/set-share-theme/): `Bool`
- [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/): `Bool`
- [`messages.startBot()`](/reference/telegram/functions/messages/start-bot/): `Updates`
- [`messages.startHistoryImport()`](/reference/telegram/functions/messages/start-history-import/): `Bool`
- [`messages.summarizeText()`](/reference/telegram/functions/messages/summarize-text/): `TextWithEntities`
- [`messages.toggleBotInAttachMenu()`](/reference/telegram/functions/messages/toggle-bot-in-attach-menu/): `Bool`
- [`messages.toggleDialogFilterTags()`](/reference/telegram/functions/messages/toggle-dialog-filter-tags/): `Bool`
- [`messages.toggleDialogPin()`](/reference/telegram/functions/messages/toggle-dialog-pin/): `Bool`
- [`messages.toggleNoForwards()`](/reference/telegram/functions/messages/toggle-no-forwards/): `Updates`
- [`messages.togglePaidReactionPrivacy()`](/reference/telegram/functions/messages/toggle-paid-reaction-privacy/): `Bool`
- [`messages.togglePeerTranslations()`](/reference/telegram/functions/messages/toggle-peer-translations/): `Bool`
- [`messages.toggleSavedDialogPin()`](/reference/telegram/functions/messages/toggle-saved-dialog-pin/): `Bool`
- [`messages.toggleStickerSets()`](/reference/telegram/functions/messages/toggle-sticker-sets/): `Bool`
- [`messages.toggleSuggestedPostApproval()`](/reference/telegram/functions/messages/toggle-suggested-post-approval/): `Updates`
- [`messages.toggleTodoCompleted()`](/reference/telegram/functions/messages/toggle-todo-completed/): `Updates`
- [`messages.transcribeAudio()`](/reference/telegram/functions/messages/transcribe-audio/): `messages.TranscribedAudio`
- [`messages.transcribeAudioFile()`](/reference/telegram/functions/messages/transcribe-audio-file/): `messages.TranscribedAudio`
- [`messages.translateRichMessage()`](/reference/telegram/functions/messages/translate-rich-message/): `messages.TranslatedRichMessage`
- [`messages.translateText()`](/reference/telegram/functions/messages/translate-text/): `messages.TranslatedText`
- [`messages.uninstallStickerSet()`](/reference/telegram/functions/messages/uninstall-sticker-set/): `Bool`
- [`messages.unpinAllMessages()`](/reference/telegram/functions/messages/unpin-all-messages/): `messages.AffectedHistory`
- [`messages.updateDialogFilter()`](/reference/telegram/functions/messages/update-dialog-filter/): `Bool`
- [`messages.updateDialogFiltersOrder()`](/reference/telegram/functions/messages/update-dialog-filters-order/): `Bool`
- [`messages.updatePinnedForumTopic()`](/reference/telegram/functions/messages/update-pinned-forum-topic/): `Updates`
- [`messages.updatePinnedMessage()`](/reference/telegram/functions/messages/update-pinned-message/): `Updates`
- [`messages.updateSavedReactionTag()`](/reference/telegram/functions/messages/update-saved-reaction-tag/): `Bool`
- [`messages.uploadEncryptedFile()`](/reference/telegram/functions/messages/upload-encrypted-file/): `EncryptedFile`
- [`messages.uploadImportedMedia()`](/reference/telegram/functions/messages/upload-imported-media/): `MessageMedia`
- [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/): `MessageMedia`
- [`messages.viewSponsoredMessage()`](/reference/telegram/functions/messages/view-sponsored-message/): `Bool`

## payments

Open [`payments`](/reference/telegram/functions/payments/) on its own (85 functions).

- [`payments.acceptStarGiftOnchainOffer()`](/reference/telegram/functions/payments/accept-star-gift-onchain-offer/): `payments.StarGiftOnchainOfferTx`
- [`payments.applyGiftCode()`](/reference/telegram/functions/payments/apply-gift-code/): `Updates`
- [`payments.assignAppStoreTransaction()`](/reference/telegram/functions/payments/assign-app-store-transaction/): `Updates`
- [`payments.assignPlayMarketTransaction()`](/reference/telegram/functions/payments/assign-play-market-transaction/): `Updates`
- [`payments.botCancelStarsSubscription()`](/reference/telegram/functions/payments/bot-cancel-stars-subscription/): `Bool`
- [`payments.buyStarGiftOnchain()`](/reference/telegram/functions/payments/buy-star-gift-onchain/): `payments.StarGiftOnchainSalePayload`
- [`payments.canPurchaseStore()`](/reference/telegram/functions/payments/can-purchase-store/): `Bool`
- [`payments.cancelStarGiftOnchainOffer()`](/reference/telegram/functions/payments/cancel-star-gift-onchain-offer/): `payments.StarGiftOnchainOfferTx`
- [`payments.cancelStarGiftOnchainSale()`](/reference/telegram/functions/payments/cancel-star-gift-onchain-sale/): `payments.StarGiftOnchainSalePayload`
- [`payments.changeStarsSubscription()`](/reference/telegram/functions/payments/change-stars-subscription/): `Bool`
- [`payments.checkCanSendGift()`](/reference/telegram/functions/payments/check-can-send-gift/): `payments.CheckCanSendGiftResult`
- [`payments.checkGiftCode()`](/reference/telegram/functions/payments/check-gift-code/): `payments.CheckedGiftCode`
- [`payments.clearSavedInfo()`](/reference/telegram/functions/payments/clear-saved-info/): `Bool`
- [`payments.connectStarRefBot()`](/reference/telegram/functions/payments/connect-star-ref-bot/): `payments.ConnectedStarRefBots`
- [`payments.convertStarGift()`](/reference/telegram/functions/payments/convert-star-gift/): `Bool`
- [`payments.craftStarGift()`](/reference/telegram/functions/payments/craft-star-gift/): `Updates`
- [`payments.createOnrampSession()`](/reference/telegram/functions/payments/create-onramp-session/): `OnrampSession`
- [`payments.createStarGiftCollection()`](/reference/telegram/functions/payments/create-star-gift-collection/): `StarGiftCollection`
- [`payments.declineStarGiftOnchainOffer()`](/reference/telegram/functions/payments/decline-star-gift-onchain-offer/): `Updates`
- [`payments.deleteStarGift()`](/reference/telegram/functions/payments/delete-star-gift/): `Bool`
- [`payments.deleteStarGiftCollection()`](/reference/telegram/functions/payments/delete-star-gift-collection/): `Bool`
- [`payments.depositStarGift()`](/reference/telegram/functions/payments/deposit-star-gift/): `payments.StarGiftDepositPayload`
- [`payments.displayStarGift()`](/reference/telegram/functions/payments/display-star-gift/): `Bool`
- [`payments.editConnectedStarRefBot()`](/reference/telegram/functions/payments/edit-connected-star-ref-bot/): `payments.ConnectedStarRefBots`
- [`payments.exportInvoice()`](/reference/telegram/functions/payments/export-invoice/): `payments.ExportedInvoice`
- [`payments.fulfillStarsSubscription()`](/reference/telegram/functions/payments/fulfill-stars-subscription/): `Bool`
- [`payments.getBankCardData()`](/reference/telegram/functions/payments/get-bank-card-data/): `payments.BankCardData`
- [`payments.getConnectedStarRefBot()`](/reference/telegram/functions/payments/get-connected-star-ref-bot/): `payments.ConnectedStarRefBots`
- [`payments.getConnectedStarRefBots()`](/reference/telegram/functions/payments/get-connected-star-ref-bots/): `payments.ConnectedStarRefBots`
- [`payments.getCraftStarGifts()`](/reference/telegram/functions/payments/get-craft-star-gifts/): `payments.SavedStarGifts`
- [`payments.getCurrencyRates()`](/reference/telegram/functions/payments/get-currency-rates/): `payments.CurrencyRates`
- [`payments.getGiveawayInfo()`](/reference/telegram/functions/payments/get-giveaway-info/): `payments.GiveawayInfo`
- [`payments.getOnrampAvailability()`](/reference/telegram/functions/payments/get-onramp-availability/): `OnrampAvailability`
- [`payments.getOnrampBaseCurrencies()`](/reference/telegram/functions/payments/get-onramp-base-currencies/): `Vector<string>`
- [`payments.getOnrampLimits()`](/reference/telegram/functions/payments/get-onramp-limits/): `OnrampLimits`
- [`payments.getOnrampProviders()`](/reference/telegram/functions/payments/get-onramp-providers/): `Vector<OnrampProviderInfo>`
- [`payments.getOnrampQuote()`](/reference/telegram/functions/payments/get-onramp-quote/): `OnrampQuote`
- [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/): `payments.PaymentForm`
- [`payments.getPaymentReceipt()`](/reference/telegram/functions/payments/get-payment-receipt/): `payments.PaymentReceipt`
- [`payments.getPremiumGiftCodeOptions()`](/reference/telegram/functions/payments/get-premium-gift-code-options/): `Vector<PremiumGiftCodeOption>`
- [`payments.getResaleStarGifts()`](/reference/telegram/functions/payments/get-resale-star-gifts/): `payments.ResaleStarGifts`
- [`payments.getResaleStarGiftsMerged()`](/reference/telegram/functions/payments/get-resale-star-gifts-merged/): `payments.ResaleStarGifts`
- [`payments.getSavedInfo()`](/reference/telegram/functions/payments/get-saved-info/): `payments.SavedInfo`
- [`payments.getSavedStarGift()`](/reference/telegram/functions/payments/get-saved-star-gift/): `payments.SavedStarGifts`
- [`payments.getSavedStarGifts()`](/reference/telegram/functions/payments/get-saved-star-gifts/): `payments.SavedStarGifts`
- [`payments.getStarGiftActiveAuctions()`](/reference/telegram/functions/payments/get-star-gift-active-auctions/): `payments.StarGiftActiveAuctions`
- [`payments.getStarGiftAuctionAcquiredGifts()`](/reference/telegram/functions/payments/get-star-gift-auction-acquired-gifts/): `payments.StarGiftAuctionAcquiredGifts`
- [`payments.getStarGiftAuctionState()`](/reference/telegram/functions/payments/get-star-gift-auction-state/): `payments.StarGiftAuctionState`
- [`payments.getStarGiftCollections()`](/reference/telegram/functions/payments/get-star-gift-collections/): `payments.StarGiftCollections`
- [`payments.getStarGiftUpgradeAttributes()`](/reference/telegram/functions/payments/get-star-gift-upgrade-attributes/): `payments.StarGiftUpgradeAttributes`
- [`payments.getStarGiftUpgradePreview()`](/reference/telegram/functions/payments/get-star-gift-upgrade-preview/): `payments.StarGiftUpgradePreview`
- [`payments.getStarGiftWithdrawalUrl()`](/reference/telegram/functions/payments/get-star-gift-withdrawal-url/): `payments.StarGiftWithdrawalUrl`
- [`payments.getStarGifts()`](/reference/telegram/functions/payments/get-star-gifts/): `payments.StarGifts`
- [`payments.getStarsGiftOptions()`](/reference/telegram/functions/payments/get-stars-gift-options/): `Vector<StarsGiftOption>`
- [`payments.getStarsGiveawayOptions()`](/reference/telegram/functions/payments/get-stars-giveaway-options/): `Vector<StarsGiveawayOption>`
- [`payments.getStarsRevenueAdsAccountUrl()`](/reference/telegram/functions/payments/get-stars-revenue-ads-account-url/): `payments.StarsRevenueAdsAccountUrl`
- [`payments.getStarsRevenueStats()`](/reference/telegram/functions/payments/get-stars-revenue-stats/): `payments.StarsRevenueStats`
- [`payments.getStarsRevenueWithdrawalUrl()`](/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url/): `payments.StarsRevenueWithdrawalUrl`
- [`payments.getStarsStatus()`](/reference/telegram/functions/payments/get-stars-status/): `payments.StarsStatus`
- [`payments.getStarsSubscriptions()`](/reference/telegram/functions/payments/get-stars-subscriptions/): `payments.StarsStatus`
- [`payments.getStarsTopupOptions()`](/reference/telegram/functions/payments/get-stars-topup-options/): `Vector<StarsTopupOption>`
- [`payments.getStarsTransactions()`](/reference/telegram/functions/payments/get-stars-transactions/): `payments.StarsStatus`
- [`payments.getStarsTransactionsByID()`](/reference/telegram/functions/payments/get-stars-transactions-by-id/): `payments.StarsStatus`
- [`payments.getSuggestedStarRefBots()`](/reference/telegram/functions/payments/get-suggested-star-ref-bots/): `payments.SuggestedStarRefBots`
- [`payments.getUniqueStarGift()`](/reference/telegram/functions/payments/get-unique-star-gift/): `payments.UniqueStarGift`
- [`payments.getUniqueStarGiftValueInfo()`](/reference/telegram/functions/payments/get-unique-star-gift-value-info/): `payments.UniqueStarGiftValueInfo`
- [`payments.launchPrepaidGiveaway()`](/reference/telegram/functions/payments/launch-prepaid-giveaway/): `Updates`
- [`payments.refundStarsCharge()`](/reference/telegram/functions/payments/refund-stars-charge/): `Updates`
- [`payments.reorderStarGiftCollections()`](/reference/telegram/functions/payments/reorder-star-gift-collections/): `Bool`
- [`payments.resolveStarGiftOffer()`](/reference/telegram/functions/payments/resolve-star-gift-offer/): `Updates`
- [`payments.saveStarGift()`](/reference/telegram/functions/payments/save-star-gift/): `Bool`
- [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/): `payments.PaymentResult`
- [`payments.sendStarGiftOffer()`](/reference/telegram/functions/payments/send-star-gift-offer/): `Updates`
- [`payments.sendStarGiftOnchainOffer()`](/reference/telegram/functions/payments/send-star-gift-onchain-offer/): `payments.StarGiftOnchainOfferTx`
- [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/): `payments.PaymentResult`
- [`payments.toggleChatStarGiftNotifications()`](/reference/telegram/functions/payments/toggle-chat-star-gift-notifications/): `Bool`
- [`payments.toggleStarGiftsPinnedToTop()`](/reference/telegram/functions/payments/toggle-star-gifts-pinned-to-top/): `Bool`
- [`payments.transferStarGift()`](/reference/telegram/functions/payments/transfer-star-gift/): `Updates`
- [`payments.updateStarGiftCollection()`](/reference/telegram/functions/payments/update-star-gift-collection/): `StarGiftCollection`
- [`payments.updateStarGiftOnchainPrice()`](/reference/telegram/functions/payments/update-star-gift-onchain-price/): `payments.StarGiftOnchainSalePayload`
- [`payments.updateStarGiftPrice()`](/reference/telegram/functions/payments/update-star-gift-price/): `Updates`
- [`payments.upgradeStarGift()`](/reference/telegram/functions/payments/upgrade-star-gift/): `Updates`
- [`payments.validateRequestedInfo()`](/reference/telegram/functions/payments/validate-requested-info/): `payments.ValidatedRequestedInfo`
- [`payments.withdrawStarGift()`](/reference/telegram/functions/payments/withdraw-star-gift/): `Bool`
- [`payments.withdrawStarsRevenueToWallet()`](/reference/telegram/functions/payments/withdraw-stars-revenue-to-wallet/): `Bool`

## phone

Open [`phone`](/reference/telegram/functions/phone/) on its own (43 functions).

- [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/): `phone.PhoneCall`
- [`phone.checkGroupCall()`](/reference/telegram/functions/phone/check-group-call/): `Vector<int>`
- [`phone.confirmCall()`](/reference/telegram/functions/phone/confirm-call/): `phone.PhoneCall`
- [`phone.createConferenceCall()`](/reference/telegram/functions/phone/create-conference-call/): `Updates`
- [`phone.createGroupCall()`](/reference/telegram/functions/phone/create-group-call/): `Updates`
- [`phone.declineConferenceCallInvite()`](/reference/telegram/functions/phone/decline-conference-call-invite/): `Updates`
- [`phone.deleteConferenceCallParticipants()`](/reference/telegram/functions/phone/delete-conference-call-participants/): `Updates`
- [`phone.deleteGroupCallMessages()`](/reference/telegram/functions/phone/delete-group-call-messages/): `Updates`
- [`phone.deleteGroupCallParticipantMessages()`](/reference/telegram/functions/phone/delete-group-call-participant-messages/): `Updates`
- [`phone.discardCall()`](/reference/telegram/functions/phone/discard-call/): `Updates`
- [`phone.discardGroupCall()`](/reference/telegram/functions/phone/discard-group-call/): `Updates`
- [`phone.editGroupCallParticipant()`](/reference/telegram/functions/phone/edit-group-call-participant/): `Updates`
- [`phone.editGroupCallTitle()`](/reference/telegram/functions/phone/edit-group-call-title/): `Updates`
- [`phone.exportGroupCallInvite()`](/reference/telegram/functions/phone/export-group-call-invite/): `phone.ExportedGroupCallInvite`
- [`phone.getCallConfig()`](/reference/telegram/functions/phone/get-call-config/): `DataJSON`
- [`phone.getGroupCall()`](/reference/telegram/functions/phone/get-group-call/): `phone.GroupCall`
- [`phone.getGroupCallChainBlocks()`](/reference/telegram/functions/phone/get-group-call-chain-blocks/): `Updates`
- [`phone.getGroupCallJoinAs()`](/reference/telegram/functions/phone/get-group-call-join-as/): `phone.JoinAsPeers`
- [`phone.getGroupCallStars()`](/reference/telegram/functions/phone/get-group-call-stars/): `phone.GroupCallStars`
- [`phone.getGroupCallStreamChannels()`](/reference/telegram/functions/phone/get-group-call-stream-channels/): `phone.GroupCallStreamChannels`
- [`phone.getGroupCallStreamRtmpUrl()`](/reference/telegram/functions/phone/get-group-call-stream-rtmp-url/): `phone.GroupCallStreamRtmpUrl`
- [`phone.getGroupParticipants()`](/reference/telegram/functions/phone/get-group-participants/): `phone.GroupParticipants`
- [`phone.inviteConferenceCallParticipant()`](/reference/telegram/functions/phone/invite-conference-call-participant/): `Updates`
- [`phone.inviteToGroupCall()`](/reference/telegram/functions/phone/invite-to-group-call/): `Updates`
- [`phone.joinGroupCall()`](/reference/telegram/functions/phone/join-group-call/): `Updates`
- [`phone.joinGroupCallPresentation()`](/reference/telegram/functions/phone/join-group-call-presentation/): `Updates`
- [`phone.leaveGroupCall()`](/reference/telegram/functions/phone/leave-group-call/): `Updates`
- [`phone.leaveGroupCallPresentation()`](/reference/telegram/functions/phone/leave-group-call-presentation/): `Updates`
- [`phone.receivedCall()`](/reference/telegram/functions/phone/received-call/): `Bool`
- [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/): `phone.PhoneCall`
- [`phone.saveCallDebug()`](/reference/telegram/functions/phone/save-call-debug/): `Bool`
- [`phone.saveCallLog()`](/reference/telegram/functions/phone/save-call-log/): `Bool`
- [`phone.saveDefaultGroupCallJoinAs()`](/reference/telegram/functions/phone/save-default-group-call-join-as/): `Bool`
- [`phone.saveDefaultSendAs()`](/reference/telegram/functions/phone/save-default-send-as/): `Bool`
- [`phone.sendConferenceCallBroadcast()`](/reference/telegram/functions/phone/send-conference-call-broadcast/): `Updates`
- [`phone.sendGroupCallEncryptedMessage()`](/reference/telegram/functions/phone/send-group-call-encrypted-message/): `Bool`
- [`phone.sendGroupCallMessage()`](/reference/telegram/functions/phone/send-group-call-message/): `Updates`
- [`phone.sendSignalingData()`](/reference/telegram/functions/phone/send-signaling-data/): `Bool`
- [`phone.setCallRating()`](/reference/telegram/functions/phone/set-call-rating/): `Updates`
- [`phone.startScheduledGroupCall()`](/reference/telegram/functions/phone/start-scheduled-group-call/): `Updates`
- [`phone.toggleGroupCallRecord()`](/reference/telegram/functions/phone/toggle-group-call-record/): `Updates`
- [`phone.toggleGroupCallSettings()`](/reference/telegram/functions/phone/toggle-group-call-settings/): `Updates`
- [`phone.toggleGroupCallStartSubscription()`](/reference/telegram/functions/phone/toggle-group-call-start-subscription/): `Updates`

## photos

Open [`photos`](/reference/telegram/functions/photos/) on its own (5 functions).

- [`photos.deletePhotos()`](/reference/telegram/functions/photos/delete-photos/): `Vector<long>`
- [`photos.getUserPhotos()`](/reference/telegram/functions/photos/get-user-photos/): `photos.Photos`
- [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/): `photos.Photo`
- [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/): `photos.Photo`
- [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/): `photos.Photo`

## premium

Open [`premium`](/reference/telegram/functions/premium/) on its own (5 functions).

- [`premium.applyBoost()`](/reference/telegram/functions/premium/apply-boost/): `premium.MyBoosts`
- [`premium.getBoostsList()`](/reference/telegram/functions/premium/get-boosts-list/): `premium.BoostsList`
- [`premium.getBoostsStatus()`](/reference/telegram/functions/premium/get-boosts-status/): `premium.BoostsStatus`
- [`premium.getMyBoosts()`](/reference/telegram/functions/premium/get-my-boosts/): `premium.MyBoosts`
- [`premium.getUserBoosts()`](/reference/telegram/functions/premium/get-user-boosts/): `premium.BoostsList`

## smsjobs

Open [`smsjobs`](/reference/telegram/functions/smsjobs/) on its own (7 functions).

- [`smsjobs.finishJob()`](/reference/telegram/functions/smsjobs/finish-job/): `Bool`
- [`smsjobs.getSmsJob()`](/reference/telegram/functions/smsjobs/get-sms-job/): `SmsJob`
- [`smsjobs.getStatus()`](/reference/telegram/functions/smsjobs/get-status/): `smsjobs.Status`
- [`smsjobs.isEligibleToJoin()`](/reference/telegram/functions/smsjobs/is-eligible-to-join/): `smsjobs.EligibilityToJoin`
- [`smsjobs.join()`](/reference/telegram/functions/smsjobs/join/): `Bool`
- [`smsjobs.leave()`](/reference/telegram/functions/smsjobs/leave/): `Bool`
- [`smsjobs.updateSettings()`](/reference/telegram/functions/smsjobs/update-settings/): `Bool`

## stats

Open [`stats`](/reference/telegram/functions/stats/) on its own (8 functions).

- [`stats.getBroadcastStats()`](/reference/telegram/functions/stats/get-broadcast-stats/): `stats.BroadcastStats`
- [`stats.getMegagroupStats()`](/reference/telegram/functions/stats/get-megagroup-stats/): `stats.MegagroupStats`
- [`stats.getMessagePublicForwards()`](/reference/telegram/functions/stats/get-message-public-forwards/): `stats.PublicForwards`
- [`stats.getMessageStats()`](/reference/telegram/functions/stats/get-message-stats/): `stats.MessageStats`
- [`stats.getPollStats()`](/reference/telegram/functions/stats/get-poll-stats/): `stats.PollStats`
- [`stats.getStoryPublicForwards()`](/reference/telegram/functions/stats/get-story-public-forwards/): `stats.PublicForwards`
- [`stats.getStoryStats()`](/reference/telegram/functions/stats/get-story-stats/): `stats.StoryStats`
- [`stats.loadAsyncGraph()`](/reference/telegram/functions/stats/load-async-graph/): `StatsGraph`

## stickers

Open [`stickers`](/reference/telegram/functions/stickers/) on its own (11 functions).

- [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/): `messages.StickerSet`
- [`stickers.changeSticker()`](/reference/telegram/functions/stickers/change-sticker/): `messages.StickerSet`
- [`stickers.changeStickerPosition()`](/reference/telegram/functions/stickers/change-sticker-position/): `messages.StickerSet`
- [`stickers.checkShortName()`](/reference/telegram/functions/stickers/check-short-name/): `Bool`
- [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/): `messages.StickerSet`
- [`stickers.deleteStickerSet()`](/reference/telegram/functions/stickers/delete-sticker-set/): `Bool`
- [`stickers.removeStickerFromSet()`](/reference/telegram/functions/stickers/remove-sticker-from-set/): `messages.StickerSet`
- [`stickers.renameStickerSet()`](/reference/telegram/functions/stickers/rename-sticker-set/): `messages.StickerSet`
- [`stickers.replaceSticker()`](/reference/telegram/functions/stickers/replace-sticker/): `messages.StickerSet`
- [`stickers.setStickerSetThumb()`](/reference/telegram/functions/stickers/set-sticker-set-thumb/): `messages.StickerSet`
- [`stickers.suggestShortName()`](/reference/telegram/functions/stickers/suggest-short-name/): `stickers.SuggestedShortName`

## stories

Open [`stories`](/reference/telegram/functions/stories/) on its own (33 functions).

- [`stories.activateStealthMode()`](/reference/telegram/functions/stories/activate-stealth-mode/): `Updates`
- [`stories.canSendStory()`](/reference/telegram/functions/stories/can-send-story/): `stories.CanSendStoryCount`
- [`stories.createAlbum()`](/reference/telegram/functions/stories/create-album/): `StoryAlbum`
- [`stories.deleteAlbum()`](/reference/telegram/functions/stories/delete-album/): `Bool`
- [`stories.deleteStories()`](/reference/telegram/functions/stories/delete-stories/): `Vector<int>`
- [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/): `Updates`
- [`stories.exportStoryLink()`](/reference/telegram/functions/stories/export-story-link/): `ExportedStoryLink`
- [`stories.getAlbumStories()`](/reference/telegram/functions/stories/get-album-stories/): `stories.Stories`
- [`stories.getAlbums()`](/reference/telegram/functions/stories/get-albums/): `stories.Albums`
- [`stories.getAllReadPeerStories()`](/reference/telegram/functions/stories/get-all-read-peer-stories/): `Updates`
- [`stories.getAllStories()`](/reference/telegram/functions/stories/get-all-stories/): `stories.AllStories`
- [`stories.getChatsToSend()`](/reference/telegram/functions/stories/get-chats-to-send/): `messages.Chats`
- [`stories.getPeerMaxIDs()`](/reference/telegram/functions/stories/get-peer-max-ids/): `Vector<RecentStory>`
- [`stories.getPeerStories()`](/reference/telegram/functions/stories/get-peer-stories/): `stories.PeerStories`
- [`stories.getPinnedStories()`](/reference/telegram/functions/stories/get-pinned-stories/): `stories.Stories`
- [`stories.getStoriesArchive()`](/reference/telegram/functions/stories/get-stories-archive/): `stories.Stories`
- [`stories.getStoriesByID()`](/reference/telegram/functions/stories/get-stories-by-id/): `stories.Stories`
- [`stories.getStoriesViews()`](/reference/telegram/functions/stories/get-stories-views/): `stories.StoryViews`
- [`stories.getStoryReactionsList()`](/reference/telegram/functions/stories/get-story-reactions-list/): `stories.StoryReactionsList`
- [`stories.getStoryViewsList()`](/reference/telegram/functions/stories/get-story-views-list/): `stories.StoryViewsList`
- [`stories.incrementStoryViews()`](/reference/telegram/functions/stories/increment-story-views/): `Bool`
- [`stories.readStories()`](/reference/telegram/functions/stories/read-stories/): `Vector<int>`
- [`stories.reorderAlbums()`](/reference/telegram/functions/stories/reorder-albums/): `Bool`
- [`stories.report()`](/reference/telegram/functions/stories/report/): `ReportResult`
- [`stories.searchPosts()`](/reference/telegram/functions/stories/search-posts/): `stories.FoundStories`
- [`stories.sendReaction()`](/reference/telegram/functions/stories/send-reaction/): `Updates`
- [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/): `Updates`
- [`stories.startLive()`](/reference/telegram/functions/stories/start-live/): `Updates`
- [`stories.toggleAllStoriesHidden()`](/reference/telegram/functions/stories/toggle-all-stories-hidden/): `Bool`
- [`stories.togglePeerStoriesHidden()`](/reference/telegram/functions/stories/toggle-peer-stories-hidden/): `Bool`
- [`stories.togglePinned()`](/reference/telegram/functions/stories/toggle-pinned/): `Vector<int>`
- [`stories.togglePinnedToTop()`](/reference/telegram/functions/stories/toggle-pinned-to-top/): `Bool`
- [`stories.updateAlbum()`](/reference/telegram/functions/stories/update-album/): `StoryAlbum`

## toncenter

Open [`toncenter`](/reference/telegram/functions/toncenter/) on its own (2 functions).

- [`toncenter.getStreamingUrl()`](/reference/telegram/functions/toncenter/get-streaming-url/): `toncenter.StreamingUrl`
- [`toncenter.performApiRequest()`](/reference/telegram/functions/toncenter/perform-api-request/): `toncenter.ApiResponse`

## updates

Open [`updates`](/reference/telegram/functions/updates/) on its own (3 functions).

- [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/): `updates.ChannelDifference`
- [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/): `updates.Difference`
- [`updates.getState()`](/reference/telegram/functions/updates/get-state/): `updates.State`

## upload

Open [`upload`](/reference/telegram/functions/upload/) on its own (8 functions).

- [`upload.getCdnFile()`](/reference/telegram/functions/upload/get-cdn-file/): `upload.CdnFile`
- [`upload.getCdnFileHashes()`](/reference/telegram/functions/upload/get-cdn-file-hashes/): `Vector<FileHash>`
- [`upload.getFile()`](/reference/telegram/functions/upload/get-file/): `upload.File`
- [`upload.getFileHashes()`](/reference/telegram/functions/upload/get-file-hashes/): `Vector<FileHash>`
- [`upload.getWebFile()`](/reference/telegram/functions/upload/get-web-file/): `upload.WebFile`
- [`upload.reuploadCdnFile()`](/reference/telegram/functions/upload/reupload-cdn-file/): `Vector<FileHash>`
- [`upload.saveBigFilePart()`](/reference/telegram/functions/upload/save-big-file-part/): `Bool`
- [`upload.saveFilePart()`](/reference/telegram/functions/upload/save-file-part/): `Bool`

## users

Open [`users`](/reference/telegram/functions/users/) on its own (7 functions).

- [`users.getFullUser()`](/reference/telegram/functions/users/get-full-user/): `users.UserFull`
- [`users.getRequirementsToContact()`](/reference/telegram/functions/users/get-requirements-to-contact/): `Vector<RequirementToContact>`
- [`users.getSavedMusic()`](/reference/telegram/functions/users/get-saved-music/): `users.SavedMusic`
- [`users.getSavedMusicByID()`](/reference/telegram/functions/users/get-saved-music-by-id/): `users.SavedMusic`
- [`users.getUsers()`](/reference/telegram/functions/users/get-users/): `Vector<User>`
- [`users.setSecureValueErrors()`](/reference/telegram/functions/users/set-secure-value-errors/): `Bool`
- [`users.suggestBirthday()`](/reference/telegram/functions/users/suggest-birthday/): `Updates`

## wallet

Open [`wallet`](/reference/telegram/functions/wallet/) on its own (29 functions).

- [`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/): `WalletState`
- [`wallet.enableBackup()`](/reference/telegram/functions/wallet/enable-backup/): `WalletState`
- [`wallet.exportSecretPhrase()`](/reference/telegram/functions/wallet/export-secret-phrase/): `wallet.SecretPhraseParts`
- [`wallet.fetchEncryptedSecretPhrasePart()`](/reference/telegram/functions/wallet/fetch-encrypted-secret-phrase-part/): `wallet.EncryptedSecretPhrasePart`
- [`wallet.getBackupHolderDcs()`](/reference/telegram/functions/wallet/get-backup-holder-dcs/): `Vector<wallet.HolderDc>`
- [`wallet.getExistingWaltBalance()`](/reference/telegram/functions/wallet/get-existing-walt-balance/): `wallet.ExistingBalance`
- [`wallet.getGaslessInfo()`](/reference/telegram/functions/wallet/get-gasless-info/): `Updates`
- [`wallet.getNfts()`](/reference/telegram/functions/wallet/get-nfts/): `wallet.NftItems`
- [`wallet.getProofChallenge()`](/reference/telegram/functions/wallet/get-proof-challenge/): `wallet.ProofChallenge`
- [`wallet.getStakingInfo()`](/reference/telegram/functions/wallet/get-staking-info/): `wallet.StakingInfo`
- [`wallet.getState()`](/reference/telegram/functions/wallet/get-state/): `WalletState`
- [`wallet.getTransactions()`](/reference/telegram/functions/wallet/get-transactions/): `wallet.Transactions`
- [`wallet.getTransactionsByIDs()`](/reference/telegram/functions/wallet/get-transactions-by-ids/): `wallet.Transactions`
- [`wallet.getTransactionsByMsgHash()`](/reference/telegram/functions/wallet/get-transactions-by-msg-hash/): `wallet.Transactions`
- [`wallet.getUserAddresses()`](/reference/telegram/functions/wallet/get-user-addresses/): `wallet.UserAddresses`
- [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/): `WalletState`
- [`wallet.sendTransfer()`](/reference/telegram/functions/wallet/send-transfer/): `Updates`
- [`wallet.setCardStickers()`](/reference/telegram/functions/wallet/set-card-stickers/): `wallet.Card`
- [`wallet.stake()`](/reference/telegram/functions/wallet/stake/): `wallet.StakingPrepared`
- [`wallet.tonConnectClaimRequest()`](/reference/telegram/functions/wallet/ton-connect-claim-request/): `Bool`
- [`wallet.tonConnectCloseSession()`](/reference/telegram/functions/wallet/ton-connect-close-session/): `Bool`
- [`wallet.tonConnectCreateSession()`](/reference/telegram/functions/wallet/ton-connect-create-session/): `TonConnectSession`
- [`wallet.tonConnectGetPending()`](/reference/telegram/functions/wallet/ton-connect-get-pending/): `wallet.TonConnectPending`
- [`wallet.tonConnectGetSessions()`](/reference/telegram/functions/wallet/ton-connect-get-sessions/): `wallet.TonConnectSessions`
- [`wallet.tonConnectNextEventId()`](/reference/telegram/functions/wallet/ton-connect-next-event-id/): `TonConnectNextEventId`
- [`wallet.tonConnectRegisterKey()`](/reference/telegram/functions/wallet/ton-connect-register-key/): `wallet.TonConnectChallenge`
- [`wallet.tonConnectSubmitConnectResult()`](/reference/telegram/functions/wallet/ton-connect-submit-connect-result/): `Bool`
- [`wallet.tonConnectSubmitResponse()`](/reference/telegram/functions/wallet/ton-connect-submit-response/): `Bool`
- [`wallet.unstake()`](/reference/telegram/functions/wallet/unstake/): `wallet.StakingPrepared`

## Canonical source

https://raw.githubusercontent.com/tdlib/td/48b4c4b1aaa24244f6a1795a39c9d33c2e73b06b/td/generate/scheme/telegram_api.tl

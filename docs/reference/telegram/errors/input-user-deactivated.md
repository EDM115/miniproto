---
title: "INPUT_USER_DEACTIVATED"
description: "The specified user was deleted."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INPUT_USER_DEACTIVATED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified user was deleted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.editBanned()`](/reference/telegram/functions/channels/edit-banned/), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.reportSpam()`](/reference/telegram/functions/channels/report-spam/), [`contacts.block()`](/reference/telegram/functions/contacts/block/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/), [`messages.deleteChatUser()`](/reference/telegram/functions/messages/delete-chat-user/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.exportChatInvite()`](/reference/telegram/functions/messages/export-chat-invite/), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.getInlineBotResults()`](/reference/telegram/functions/messages/get-inline-bot-results/), [`messages.hideChatJoinRequest()`](/reference/telegram/functions/messages/hide-chat-join-request/), [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/), [`messages.saveDraft()`](/reference/telegram/functions/messages/save-draft/), [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendScreenshotNotification()`](/reference/telegram/functions/messages/send-screenshot-notification/), [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`messages.startBot()`](/reference/telegram/functions/messages/start-bot/), [`messages.unpinAllMessages()`](/reference/telegram/functions/messages/unpin-all-messages/), [`messages.updatePinnedMessage()`](/reference/telegram/functions/messages/update-pinned-message/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/), [`payments.getStarsGiftOptions()`](/reference/telegram/functions/payments/get-stars-gift-options/), [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/)

## Python error class

```python
from miniproto.errors import InputUserDeactivated
```

Public access: `miniproto.errors.InputUserDeactivated`.

[Schema sources](/reference/telegram/#provenance)

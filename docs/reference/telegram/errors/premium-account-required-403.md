---
title: "PREMIUM_ACCOUNT_REQUIRED"
description: "A premium account is required to execute this action."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:PREMIUM_ACCOUNT_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A premium account is required to execute this action.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`account.createBusinessChatLink()`](/reference/telegram/functions/account/create-business-chat-link/), [`account.editBusinessChatLink()`](/reference/telegram/functions/account/edit-business-chat-link/), [`account.setGlobalPrivacySettings()`](/reference/telegram/functions/account/set-global-privacy-settings/), [`account.updateColor()`](/reference/telegram/functions/account/update-color/), [`account.updateEmojiStatus()`](/reference/telegram/functions/account/update-emoji-status/), `channels.createForumTopic` (unavailable in this API snapshot), [`channels.searchPosts()`](/reference/telegram/functions/channels/search-posts/), [`messages.checkQuickReplyShortcut()`](/reference/telegram/functions/messages/check-quick-reply-shortcut/), [`messages.createForumTopic()`](/reference/telegram/functions/messages/create-forum-topic/), [`messages.editQuickReplyShortcut()`](/reference/telegram/functions/messages/edit-quick-reply-shortcut/), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.reorderQuickReplies()`](/reference/telegram/functions/messages/reorder-quick-replies/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendQuickReplyMessages()`](/reference/telegram/functions/messages/send-quick-reply-messages/), [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/), [`messages.toggleDialogFilterTags()`](/reference/telegram/functions/messages/toggle-dialog-filter-tags/), [`messages.transcribeAudio()`](/reference/telegram/functions/messages/transcribe-audio/), [`messages.updateSavedReactionTag()`](/reference/telegram/functions/messages/update-saved-reaction-tag/)

## Python error class

```python
from miniproto.errors import PremiumAccountRequired403
```

Public access: `miniproto.errors.PremiumAccountRequired403`.

[Schema sources](/reference/telegram/#provenance)

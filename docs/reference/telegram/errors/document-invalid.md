---
title: "DOCUMENT_INVALID"
description: "The specified document is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:DOCUMENT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified document is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.createBusinessChatLink()`](/reference/telegram/functions/account/create-business-chat-link/), [`account.saveMusic()`](/reference/telegram/functions/account/save-music/), [`account.updateColor()`](/reference/telegram/functions/account/update-color/), [`account.updateEmojiStatus()`](/reference/telegram/functions/account/update-emoji-status/), `channels.createForumTopic` (unavailable in this API snapshot), `channels.editForumTopic` (unavailable in this API snapshot), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/), [`messages.setChatAvailableReactions()`](/reference/telegram/functions/messages/set-chat-available-reactions/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`upload.getWebFile()`](/reference/telegram/functions/upload/get-web-file/)

## Python error class

```python
from miniproto.errors import DocumentInvalid
```

Public access: `miniproto.errors.DocumentInvalid`.

[Schema sources](/reference/telegram/#provenance)

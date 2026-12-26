---
title: "INVITE_HASH_EXPIRED"
description: "The invite link has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITE_HASH_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The invite link has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.exportInvite` (unavailable in this API snapshot), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/), [`messages.checkChatInvite()`](/reference/telegram/functions/messages/check-chat-invite/), [`messages.deleteExportedChatInvite()`](/reference/telegram/functions/messages/delete-exported-chat-invite/), [`messages.editExportedChatInvite()`](/reference/telegram/functions/messages/edit-exported-chat-invite/), [`messages.getChatInviteImporters()`](/reference/telegram/functions/messages/get-chat-invite-importers/), [`messages.getExportedChatInvite()`](/reference/telegram/functions/messages/get-exported-chat-invite/), [`messages.hideAllChatJoinRequests()`](/reference/telegram/functions/messages/hide-all-chat-join-requests/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

## Python error class

```python
from miniproto.errors import InviteHashExpired
```

Public access: `miniproto.errors.InviteHashExpired`.

[Schema sources](/reference/telegram/#provenance)

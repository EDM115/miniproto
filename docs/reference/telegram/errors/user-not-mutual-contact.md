---
title: "USER_NOT_MUTUAL_CONTACT"
description: "The provided user is not a mutual contact."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_NOT_MUTUAL_CONTACT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided user is not a mutual contact.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.checkHistoryImportPeer()`](/reference/telegram/functions/messages/check-history-import-peer/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.initHistoryImport()`](/reference/telegram/functions/messages/init-history-import/)

## Python error class

```python
from miniproto.errors import UserNotMutualContact
```

Public access: `miniproto.errors.UserNotMutualContact`.

[Schema sources](/reference/telegram/#provenance)

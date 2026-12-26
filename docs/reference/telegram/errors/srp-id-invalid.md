---
title: "SRP_ID_INVALID"
description: "Invalid SRP ID provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SRP_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid SRP ID provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), `channels.editCreator` (unavailable in this API snapshot), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/)

## Python error class

```python
from miniproto.errors import SrpIdInvalid
```

Public access: `miniproto.errors.SrpIdInvalid`.

[Schema sources](/reference/telegram/#provenance)

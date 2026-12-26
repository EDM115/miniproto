---
title: "BUTTON_USER_PRIVACY_RESTRICTED"
description: "The privacy setting of the user specified in a [inputKeyboardButtonUserProfile](https://core.telegram.org/constructor/inputKeyboardButtonUserProfile) button do not allow creating such a button."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUTTON_USER_PRIVACY_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The privacy setting of the user specified in a [inputKeyboardButtonUserProfile](https://core.telegram.org/constructor/inputKeyboardButtonUserProfile) button do not allow creating such a button.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import ButtonUserPrivacyRestricted
```

Public access: `miniproto.errors.ButtonUserPrivacyRestricted`.

[Schema sources](/reference/telegram/#provenance)

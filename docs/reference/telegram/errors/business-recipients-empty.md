---
title: "BUSINESS_RECIPIENTS_EMPTY"
description: "You didn't set any flag in inputBusinessBotRecipients, thus the bot cannot work with *any* peer."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUSINESS_RECIPIENTS_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You didn't set any flag in inputBusinessBotRecipients, thus the bot cannot work with *any* peer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updateConnectedBot()`](/reference/telegram/functions/account/update-connected-bot/)

## Python error class

```python
from miniproto.errors import BusinessRecipientsEmpty
```

Public access: `miniproto.errors.BusinessRecipientsEmpty`.

[Schema sources](/reference/telegram/#provenance)

---
title: "YOUR_PRIVACY_RESTRICTED"
description: "You cannot fetch the read date of this message because you have disallowed other users to do so for *your* messages; to fix, allow other users to see *your* exact last online date OR purchase a [Telegram Premium](https://core.telegram.org/api/premium) subscription."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:YOUR_PRIVACY_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot fetch the read date of this message because you have disallowed other users to do so for *your* messages; to fix, allow other users to see *your* exact last online date OR purchase a [Telegram Premium](https://core.telegram.org/api/premium) subscription.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.getOutboxReadDate()`](/reference/telegram/functions/messages/get-outbox-read-date/)

## Python error class

```python
from miniproto.errors import YourPrivacyRestricted
```

Public access: `miniproto.errors.YourPrivacyRestricted`.

[Schema sources](/reference/telegram/#provenance)

---
title: "BOT_ACCESS_FORBIDDEN"
description: "The specified method *can* be used over a [business connection](https://core.telegram.org/api/bots/connected-business-bots) for some operations, but the specified query attempted an operation that is not allowed over a business connection."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:BOT_ACCESS_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified method *can* be used over a [business connection](https://core.telegram.org/api/bots/connected-business-bots) for some operations, but the specified query attempted an operation that is not allowed over a business connection.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`account.setGlobalPrivacySettings()`](/reference/telegram/functions/account/set-global-privacy-settings/), [`messages.deleteMessages()`](/reference/telegram/functions/messages/delete-messages/), [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.getStarsStatus()`](/reference/telegram/functions/payments/get-stars-status/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/), [`stories.deleteStories()`](/reference/telegram/functions/stories/delete-stories/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import BotAccessForbidden
```

Public access: `miniproto.errors.BotAccessForbidden`.

[Schema sources](/reference/telegram/#provenance)

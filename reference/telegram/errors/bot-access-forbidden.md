# BOT_ACCESS_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/bot-access-forbidden/

The specified method *can* be used over a [business connection](https://core.telegram.org/api/bots/connected-business-bots) for some operations, but the specified query attempted an operation that is not allowed over a business connection.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`account.setGlobalPrivacySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-global-privacy-settings.md), [`messages.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-messages.md), [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.getStarsStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-status.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md), [`stories.deleteStories()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/delete-stories.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md)

## Python error class

```python
from miniproto.errors import BotAccessForbidden
```

Public access: `miniproto.errors.BotAccessForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

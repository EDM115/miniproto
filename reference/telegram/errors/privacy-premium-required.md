# PRIVACY_PREMIUM_REQUIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/privacy-premium-required/

You need a [Telegram Premium subscription](https://core.telegram.org/api/premium) to send a message to this user.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import PrivacyPremiumRequired
```

Public access: `miniproto.errors.PrivacyPremiumRequired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

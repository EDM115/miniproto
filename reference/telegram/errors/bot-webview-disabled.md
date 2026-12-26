# BOT_WEBVIEW_DISABLED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/bot-webview-disabled/

A webview cannot be opened in the specified conditions: emitted for example if `from_bot_menu` or `url` are set and `peer` is not the chat with the bot.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md)

## Python error class

```python
from miniproto.errors import BotWebviewDisabled
```

Public access: `miniproto.errors.BotWebviewDisabled`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

---
title: "BOT_WEBVIEW_DISABLED"
description: "A webview cannot be opened in the specified conditions: emitted for example if `from_bot_menu` or `url` are set and `peer` is not the chat with the bot."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_WEBVIEW_DISABLED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A webview cannot be opened in the specified conditions: emitted for example if `from_bot_menu` or `url` are set and `peer` is not the chat with the bot.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/)

## Python error class

```python
from miniproto.errors import BotWebviewDisabled
```

Public access: `miniproto.errors.BotWebviewDisabled`.

[Schema sources](/reference/telegram/#provenance)

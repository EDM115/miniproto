---
title: "URL_INVALID"
description: "Invalid URL provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:URL_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid URL provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.toggleWebBrowserSettingsException()`](/reference/telegram/functions/account/toggle-web-browser-settings-exception/), [`messages.checkUrlAuthMatchCode()`](/reference/telegram/functions/messages/check-url-auth-match-code/), [`messages.declineUrlAuth()`](/reference/telegram/functions/messages/decline-url-auth/), [`messages.requestSimpleWebView()`](/reference/telegram/functions/messages/request-simple-web-view/), [`messages.requestUrlAuth()`](/reference/telegram/functions/messages/request-url-auth/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/), [`messages.setBotCallbackAnswer()`](/reference/telegram/functions/messages/set-bot-callback-answer/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import UrlInvalid
```

Public access: `miniproto.errors.UrlInvalid`.

[Schema sources](/reference/telegram/#provenance)

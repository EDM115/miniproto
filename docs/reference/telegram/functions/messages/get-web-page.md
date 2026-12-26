---
title: "messages.getWebPage"
description: "Telegram function messages.getWebPage() returning messages.WebPage."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getWebPage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8d9692a3"
---

## Signature

```tl
messages.getWebPage#8d9692a3 url:string hash:int = messages.WebPage;
```

## Result type

`messages.WebPage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetWebPage
```

Public access: `miniproto.raw.functions.MessagesGetWebPage`.

## Result family

[`messages.WebPage`](/reference/telegram/types/results/messages-web-page/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`WC_CONVERT_URL_INVALID`](/reference/telegram/errors/wc-convert-url-invalid/) | WC convert URL invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.WebPage`](/reference/telegram/types/results/messages-web-page/)
Known selected constructors: [`messages.webPage`](/reference/telegram/types/messages/web-page/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

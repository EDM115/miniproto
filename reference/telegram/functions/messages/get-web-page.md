# messages.getWebPage()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-web-page/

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

[`messages.WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-web-page.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`WC_CONVERT_URL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/wc-convert-url-invalid.md) | WC convert URL invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-web-page.md)
Known selected constructors: [`messages.webPage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

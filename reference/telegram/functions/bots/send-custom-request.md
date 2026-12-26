# bots.sendCustomRequest()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/bots/send-custom-request/

## Signature

```tl
bots.sendCustomRequest#aa2769ed custom_method:string params:DataJSON = DataJSON;
```

## Result type

`DataJSON`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| custom_method | string | — | — |  |
| params | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.functions import BotsSendCustomRequest
```

Public access: `miniproto.raw.functions.BotsSendCustomRequest`.

## Result family

[`DataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/results/data-json.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`DATA_JSON_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/data-json-invalid.md) | The provided JSON data is invalid. |
| 400 | [`METHOD_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/method-invalid.md) | The specified method is invalid. |
| 400 | [`USER_BOT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-required.md) | This method can only be called by a bot. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`DataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/results/data-json.md)
Known selected constructors: [`dataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/base/data-json.md)

## Returned types

[`DataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/results/data-json.md)
Known selected constructors: [`dataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/base/data-json.md)

## Related methods

[`bots.answerWebhookJSONQuery()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/answer-webhook-jsonquery.md), [`bots.invokeWebViewCustomMethod()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/invoke-web-view-custom-method.md), [`help.acceptTermsOfService()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/accept-terms-of-service.md), [`messages.requestAppWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-app-web-view.md), [`messages.requestChatJoinWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-chat-join-web-view.md), [`messages.requestMainWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-main-web-view.md), [`messages.requestSimpleWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-simple-web-view.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md), [`payments.assignPlayMarketTransaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/assign-play-market-transaction.md), [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`phone.createConferenceCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/create-conference-call.md), [`phone.getCallConfig()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-call-config.md), [`phone.joinGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call.md), [`phone.joinGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call-presentation.md), [`phone.saveCallDebug()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-debug.md)

## Availability evidence

- bot only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

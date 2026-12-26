# messages.requestChatJoinWebView()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-chat-join-web-view/

## Signature

```tl
messages.requestChatJoinWebView#ba9ee679 flags:# query_id:long theme_params:flags.0?DataJSON platform:string = WebViewResult;
```

## Result type

`WebViewResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| query_id | long | — | — |  |
| theme_params | flags.0?DataJSON | flags.0 | — |  |
| platform | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| theme_params | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesRequestChatJoinWebView
```

Public access: `miniproto.raw.functions.MessagesRequestChatJoinWebView`.

## Result family

[`WebViewResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-view-result.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`DataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/results/data-json.md)
Known selected constructors: [`dataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/base/data-json.md)

## Returned types

[`WebViewResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-view-result.md)
Known selected constructors: [`webViewResultUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-view-result-url.md)

## Related methods

[`bots.answerWebhookJSONQuery()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/answer-webhook-jsonquery.md), [`bots.invokeWebViewCustomMethod()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/invoke-web-view-custom-method.md), [`bots.sendCustomRequest()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/send-custom-request.md), [`help.acceptTermsOfService()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/accept-terms-of-service.md), [`messages.requestAppWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-app-web-view.md), [`messages.requestMainWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-main-web-view.md), [`messages.requestSimpleWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-simple-web-view.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md), [`payments.assignPlayMarketTransaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/assign-play-market-transaction.md), [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`phone.createConferenceCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/create-conference-call.md), [`phone.getCallConfig()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-call-config.md), [`phone.joinGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call.md), [`phone.joinGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call-presentation.md), [`phone.saveCallDebug()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-debug.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

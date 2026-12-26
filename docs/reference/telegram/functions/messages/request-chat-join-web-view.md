---
title: "messages.requestChatJoinWebView"
description: "Telegram function messages.requestChatJoinWebView() returning WebViewResult."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.requestChatJoinWebView"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xba9ee679"
---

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

[`WebViewResult`](/reference/telegram/types/results/web-view-result/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`DataJSON`](/reference/telegram/types/results/data-json/)
Known selected constructors: [`dataJSON`](/reference/telegram/types/base/data-json/)

## Returned types

[`WebViewResult`](/reference/telegram/types/results/web-view-result/)
Known selected constructors: [`webViewResultUrl`](/reference/telegram/types/base/web-view-result-url/)

## Related methods

[`bots.answerWebhookJSONQuery()`](/reference/telegram/functions/bots/answer-webhook-jsonquery/), [`bots.invokeWebViewCustomMethod()`](/reference/telegram/functions/bots/invoke-web-view-custom-method/), [`bots.sendCustomRequest()`](/reference/telegram/functions/bots/send-custom-request/), [`help.acceptTermsOfService()`](/reference/telegram/functions/help/accept-terms-of-service/), [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/), [`messages.requestMainWebView()`](/reference/telegram/functions/messages/request-main-web-view/), [`messages.requestSimpleWebView()`](/reference/telegram/functions/messages/request-simple-web-view/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/), [`payments.assignPlayMarketTransaction()`](/reference/telegram/functions/payments/assign-play-market-transaction/), [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`phone.createConferenceCall()`](/reference/telegram/functions/phone/create-conference-call/), [`phone.getCallConfig()`](/reference/telegram/functions/phone/get-call-config/), [`phone.joinGroupCall()`](/reference/telegram/functions/phone/join-group-call/), [`phone.joinGroupCallPresentation()`](/reference/telegram/functions/phone/join-group-call-presentation/), [`phone.saveCallDebug()`](/reference/telegram/functions/phone/save-call-debug/)

[Schema sources](/reference/telegram/#provenance)

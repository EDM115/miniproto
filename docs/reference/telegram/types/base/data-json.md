---
title: "dataJSON"
description: "Telegram type dataJSON returning DataJSON."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "dataJSON"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7d748d04"
---

## Signature

```tl
dataJSON#7d748d04 data:string = DataJSON;
```

## Result type

`DataJSON`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| data | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import DataJSON
```

Public access: `miniproto.raw.types.DataJSON`.

## Result family

[`DataJSON`](/reference/telegram/types/results/data-json/)

## Relationships

- Result family: [`DataJSON`](/reference/telegram/types/results/data-json/)
- Accepted by: [`bots.answerWebhookJSONQuery()`](/reference/telegram/functions/bots/answer-webhook-jsonquery/), [`bots.invokeWebViewCustomMethod()`](/reference/telegram/functions/bots/invoke-web-view-custom-method/), [`bots.sendCustomRequest()`](/reference/telegram/functions/bots/send-custom-request/), [`help.acceptTermsOfService()`](/reference/telegram/functions/help/accept-terms-of-service/), [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/), [`messages.requestChatJoinWebView()`](/reference/telegram/functions/messages/request-chat-join-web-view/), [`messages.requestMainWebView()`](/reference/telegram/functions/messages/request-main-web-view/), [`messages.requestSimpleWebView()`](/reference/telegram/functions/messages/request-simple-web-view/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/), [`payments.assignPlayMarketTransaction()`](/reference/telegram/functions/payments/assign-play-market-transaction/), [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`phone.createConferenceCall()`](/reference/telegram/functions/phone/create-conference-call/), [`phone.joinGroupCall()`](/reference/telegram/functions/phone/join-group-call/), [`phone.joinGroupCallPresentation()`](/reference/telegram/functions/phone/join-group-call-presentation/), [`phone.saveCallDebug()`](/reference/telegram/functions/phone/save-call-debug/), [`account.passkeyRegistrationOptions`](/reference/telegram/types/account/passkey-registration-options/), [`auth.passkeyLoginOptions`](/reference/telegram/types/auth/passkey-login-options/), [`help.passportConfig`](/reference/telegram/types/help/passport-config/), [`help.termsOfService`](/reference/telegram/types/help/terms-of-service/), [`inputBotInlineMessageMediaInvoice`](/reference/telegram/types/base/input-bot-inline-message-media-invoice/), [`inputMediaInvoice`](/reference/telegram/types/base/input-media-invoice/), [`inputPasskeyResponseLogin`](/reference/telegram/types/base/input-passkey-response-login/), [`inputPasskeyResponseRegister`](/reference/telegram/types/base/input-passkey-response-register/), [`inputPaymentCredentials`](/reference/telegram/types/base/input-payment-credentials/), [`inputPaymentCredentialsApplePay`](/reference/telegram/types/base/input-payment-credentials-apple-pay/), [`inputPaymentCredentialsGooglePay`](/reference/telegram/types/base/input-payment-credentials-google-pay/), [`payments.paymentForm`](/reference/telegram/types/payments/payment-form/), [`phoneCall`](/reference/telegram/types/base/phone-call/), [`sendMessageEmojiInteraction`](/reference/telegram/types/base/send-message-emoji-interaction/), [`statsGraph`](/reference/telegram/types/base/stats-graph/), [`toncenter.apiResponse`](/reference/telegram/types/toncenter/api-response/), [`updateBotWebhookJSON`](/reference/telegram/types/base/update-bot-webhook-json/), [`updateBotWebhookJSONQuery`](/reference/telegram/types/base/update-bot-webhook-jsonquery/), [`updateGroupCallConnection`](/reference/telegram/types/base/update-group-call-connection/), [`wallet.nftItem`](/reference/telegram/types/wallet/nft-item/), [`widgetQueryTypeSignData`](/reference/telegram/types/base/widget-query-type-sign-data/)
- Returned by: [`bots.invokeWebViewCustomMethod()`](/reference/telegram/functions/bots/invoke-web-view-custom-method/), [`bots.sendCustomRequest()`](/reference/telegram/functions/bots/send-custom-request/), [`phone.getCallConfig()`](/reference/telegram/functions/phone/get-call-config/)

[Schema sources](/reference/telegram/#provenance)

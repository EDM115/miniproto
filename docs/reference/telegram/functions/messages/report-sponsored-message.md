---
title: "messages.reportSponsoredMessage"
description: "Telegram function messages.reportSponsoredMessage() returning channels.SponsoredMessageReportResult."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.reportSponsoredMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x12cbf0c4"
---

## Signature

```tl
messages.reportSponsoredMessage#12cbf0c4 random_id:bytes option:bytes = channels.SponsoredMessageReportResult;
```

## Result type

`channels.SponsoredMessageReportResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| random_id | bytes | — | — |  |
| option | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesReportSponsoredMessage
```

Public access: `miniproto.raw.functions.MessagesReportSponsoredMessage`.

## Result family

[`channels.SponsoredMessageReportResult`](/reference/telegram/types/results/channels-sponsored-message-report-result/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`channels.SponsoredMessageReportResult`](/reference/telegram/types/results/channels-sponsored-message-report-result/)
Known selected constructors: [`channels.sponsoredMessageReportResultAdsHidden`](/reference/telegram/types/channels/sponsored-message-report-result-ads-hidden/), [`channels.sponsoredMessageReportResultChooseOption`](/reference/telegram/types/channels/sponsored-message-report-result-choose-option/), [`channels.sponsoredMessageReportResultReported`](/reference/telegram/types/channels/sponsored-message-report-result-reported/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

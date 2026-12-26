# messages.reportSponsoredMessage()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-sponsored-message/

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

[`channels.SponsoredMessageReportResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-sponsored-message-report-result.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`channels.SponsoredMessageReportResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-sponsored-message-report-result.md)
Known selected constructors: [`channels.sponsoredMessageReportResultAdsHidden`](https://edm115.github.io/miniproto/reference/telegram/types/channels/sponsored-message-report-result-ads-hidden.md), [`channels.sponsoredMessageReportResultChooseOption`](https://edm115.github.io/miniproto/reference/telegram/types/channels/sponsored-message-report-result-choose-option.md), [`channels.sponsoredMessageReportResultReported`](https://edm115.github.io/miniproto/reference/telegram/types/channels/sponsored-message-report-result-reported.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

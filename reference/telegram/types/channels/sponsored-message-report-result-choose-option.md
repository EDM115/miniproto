# channels.sponsoredMessageReportResultChooseOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/channels/sponsored-message-report-result-choose-option/

## Signature

```tl
channels.sponsoredMessageReportResultChooseOption#846f9e42 title:string options:Vector<SponsoredMessageReportOption> = channels.SponsoredMessageReportResult;
```

## Result type

`channels.SponsoredMessageReportResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |
| options | Vector<SponsoredMessageReportOption> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelsSponsoredMessageReportResultChooseOption
```

Public access: `miniproto.raw.types.ChannelsSponsoredMessageReportResultChooseOption`.

## Result family

[`channels.SponsoredMessageReportResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-sponsored-message-report-result.md)

## Relationships

- Result family: [`channels.SponsoredMessageReportResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-sponsored-message-report-result.md)
- Related constructors: [`channels.sponsoredMessageReportResultAdsHidden`](https://edm115.github.io/miniproto/reference/telegram/types/channels/sponsored-message-report-result-ads-hidden.md), [`channels.sponsoredMessageReportResultReported`](https://edm115.github.io/miniproto/reference/telegram/types/channels/sponsored-message-report-result-reported.md)
- Returned by: [`messages.reportSponsoredMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-sponsored-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

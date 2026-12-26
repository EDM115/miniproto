---
title: "channels.sponsoredMessageReportResultChooseOption"
description: "Telegram type channels.sponsoredMessageReportResultChooseOption returning channels.SponsoredMessageReportResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channels.sponsoredMessageReportResultChooseOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
layer: 238
schema_source: "tdlib"
constructor_id: "0x846f9e42"
---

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

[`channels.SponsoredMessageReportResult`](/reference/telegram/types/results/channels-sponsored-message-report-result/)

## Relationships

- Result family: [`channels.SponsoredMessageReportResult`](/reference/telegram/types/results/channels-sponsored-message-report-result/)
- Related constructors: [`channels.sponsoredMessageReportResultAdsHidden`](/reference/telegram/types/channels/sponsored-message-report-result-ads-hidden/), [`channels.sponsoredMessageReportResultReported`](/reference/telegram/types/channels/sponsored-message-report-result-reported/)
- Returned by: [`messages.reportSponsoredMessage()`](/reference/telegram/functions/messages/report-sponsored-message/)

[Schema sources](/reference/telegram/#provenance)

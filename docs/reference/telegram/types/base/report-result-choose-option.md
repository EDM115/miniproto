---
title: "reportResultChooseOption"
description: "Telegram type reportResultChooseOption returning ReportResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "reportResultChooseOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf0e4e0b6"
---

## Signature

```tl
reportResultChooseOption#f0e4e0b6 title:string options:Vector<MessageReportOption> = ReportResult;
```

## Result type

`ReportResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |
| options | Vector<MessageReportOption> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ReportResultChooseOption
```

Public access: `miniproto.raw.types.ReportResultChooseOption`.

## Result family

[`ReportResult`](/reference/telegram/types/results/report-result/)

## Relationships

- Result family: [`ReportResult`](/reference/telegram/types/results/report-result/)
- Related constructors: [`reportResultAddComment`](/reference/telegram/types/base/report-result-add-comment/), [`reportResultReported`](/reference/telegram/types/base/report-result-reported/)
- Returned by: [`ephemeral.reportMessage()`](/reference/telegram/functions/ephemeral/report-message/), [`messages.report()`](/reference/telegram/functions/messages/report/), [`stories.report()`](/reference/telegram/functions/stories/report/)

[Schema sources](/reference/telegram/#provenance)

# reportResultChooseOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/report-result-choose-option/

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

[`ReportResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/report-result.md)

## Relationships

- Result family: [`ReportResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/report-result.md)
- Related constructors: [`reportResultAddComment`](https://edm115.github.io/miniproto/reference/telegram/types/base/report-result-add-comment.md), [`reportResultReported`](https://edm115.github.io/miniproto/reference/telegram/types/base/report-result-reported.md)
- Returned by: [`ephemeral.reportMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/report-message.md), [`messages.report()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report.md), [`stories.report()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/report.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

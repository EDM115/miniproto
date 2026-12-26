# reportResultAddComment

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/report-result-add-comment/

## Signature

```tl
reportResultAddComment#6f09ac31 flags:# optional:flags.0?true option:bytes = ReportResult;
```

## Result type

`ReportResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| optional | flags.0?true | flags.0 | — |  |
| option | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| optional | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ReportResultAddComment
```

Public access: `miniproto.raw.types.ReportResultAddComment`.

## Result family

[`ReportResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/report-result.md)

## Relationships

- Result family: [`ReportResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/report-result.md)
- Related constructors: [`reportResultChooseOption`](https://edm115.github.io/miniproto/reference/telegram/types/base/report-result-choose-option.md), [`reportResultReported`](https://edm115.github.io/miniproto/reference/telegram/types/base/report-result-reported.md)
- Returned by: [`ephemeral.reportMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/report-message.md), [`messages.report()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report.md), [`stories.report()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/report.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

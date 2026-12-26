---
title: "reportResultAddComment"
description: "Telegram type reportResultAddComment returning ReportResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "reportResultAddComment"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6f09ac31"
---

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

[`ReportResult`](/reference/telegram/types/results/report-result/)

## Relationships

- Result family: [`ReportResult`](/reference/telegram/types/results/report-result/)
- Related constructors: [`reportResultChooseOption`](/reference/telegram/types/base/report-result-choose-option/), [`reportResultReported`](/reference/telegram/types/base/report-result-reported/)
- Returned by: [`ephemeral.reportMessage()`](/reference/telegram/functions/ephemeral/report-message/), [`messages.report()`](/reference/telegram/functions/messages/report/), [`stories.report()`](/reference/telegram/functions/stories/report/)

[Schema sources](/reference/telegram/#provenance)

---
title: "inputReportReasonViolence"
description: "Telegram type inputReportReasonViolence returning ReportReason."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputReportReasonViolence"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1e22c78d"
---

## Signature

```tl
inputReportReasonViolence#1e22c78d = ReportReason;
```

## Result type

`ReportReason`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InputReportReasonViolence
```

Public access: `miniproto.raw.types.InputReportReasonViolence`.

## Result family

[`ReportReason`](/reference/telegram/types/results/report-reason/)

## Relationships

- Result family: [`ReportReason`](/reference/telegram/types/results/report-reason/)
- Related constructors: [`inputReportReasonChildAbuse`](/reference/telegram/types/base/input-report-reason-child-abuse/), [`inputReportReasonCopyright`](/reference/telegram/types/base/input-report-reason-copyright/), [`inputReportReasonFake`](/reference/telegram/types/base/input-report-reason-fake/), [`inputReportReasonGeoIrrelevant`](/reference/telegram/types/base/input-report-reason-geo-irrelevant/), [`inputReportReasonIllegalDrugs`](/reference/telegram/types/base/input-report-reason-illegal-drugs/), [`inputReportReasonOther`](/reference/telegram/types/base/input-report-reason-other/), [`inputReportReasonPersonalDetails`](/reference/telegram/types/base/input-report-reason-personal-details/), [`inputReportReasonPornography`](/reference/telegram/types/base/input-report-reason-pornography/), [`inputReportReasonSpam`](/reference/telegram/types/base/input-report-reason-spam/)
- Accepted by: [`account.reportPeer()`](/reference/telegram/functions/account/report-peer/), [`account.reportProfilePhoto()`](/reference/telegram/functions/account/report-profile-photo/)

[Schema sources](/reference/telegram/#provenance)

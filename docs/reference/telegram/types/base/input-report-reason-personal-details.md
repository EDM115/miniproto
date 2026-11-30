---
title: "inputReportReasonPersonalDetails"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputReportReasonPersonalDetails"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x9ec7863d"
---

# `inputReportReasonPersonalDetails`

No description provided by the pinned schema.

## Signature

```tl
inputReportReasonPersonalDetails#9ec7863d = ReportReason;
```

## Result type

`ReportReason`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InputReportReasonPersonalDetails
```

Public access: `miniproto.raw.types.InputReportReasonPersonalDetails`.

## Class reference

```python
from miniproto.raw.types import InputReportReasonPersonalDetails

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputReportReasonPersonalDetails
```

## Result family

[`ReportReason`](/reference/telegram/types/results/report-reason/)

## Relationships

- Result family: [`ReportReason`](/reference/telegram/types/results/report-reason/)
- Related constructors: [`inputReportReasonChildAbuse`](/reference/telegram/types/base/input-report-reason-child-abuse/), [`inputReportReasonCopyright`](/reference/telegram/types/base/input-report-reason-copyright/), [`inputReportReasonFake`](/reference/telegram/types/base/input-report-reason-fake/), [`inputReportReasonGeoIrrelevant`](/reference/telegram/types/base/input-report-reason-geo-irrelevant/), [`inputReportReasonIllegalDrugs`](/reference/telegram/types/base/input-report-reason-illegal-drugs/), [`inputReportReasonOther`](/reference/telegram/types/base/input-report-reason-other/), [`inputReportReasonPornography`](/reference/telegram/types/base/input-report-reason-pornography/), [`inputReportReasonSpam`](/reference/telegram/types/base/input-report-reason-spam/), [`inputReportReasonViolence`](/reference/telegram/types/base/input-report-reason-violence/)
- Accepted by: [`account.reportPeer`](/reference/telegram/functions/account/report-peer/), [`account.reportProfilePhoto`](/reference/telegram/functions/account/report-profile-photo/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret

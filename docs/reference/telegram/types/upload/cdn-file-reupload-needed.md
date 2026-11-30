---
title: "upload.cdnFileReuploadNeeded"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "upload.cdnFileReuploadNeeded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "upload"
schema_source: "tdlib"
constructor_id: "0xeea8e46e"
---

# `upload.cdnFileReuploadNeeded`

No description provided by the pinned schema.

## Signature

```tl
upload.cdnFileReuploadNeeded#eea8e46e request_token:bytes = upload.CdnFile;
```

## Result type

`upload.CdnFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| request_token | bytes | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import UploadCdnFileReuploadNeeded
```

Public access: `miniproto.raw.types.UploadCdnFileReuploadNeeded`.

## Class reference

```python
from miniproto.raw.types import UploadCdnFileReuploadNeeded

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = UploadCdnFileReuploadNeeded
```

## Result family

[`upload.CdnFile`](/reference/telegram/types/results/upload-cdn-file/)

## Relationships

- Result family: [`upload.CdnFile`](/reference/telegram/types/results/upload-cdn-file/)
- Related constructors: [`upload.cdnFile`](/reference/telegram/types/upload/cdn-file/)
- Returned by: [`upload.getCdnFile`](/reference/telegram/functions/upload/get-cdn-file/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret

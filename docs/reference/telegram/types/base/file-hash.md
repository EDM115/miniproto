---
title: "fileHash"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "fileHash"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xf39b035c"
---

# `fileHash`

No description provided by the pinned schema.

## Signature

```tl
fileHash#f39b035c offset:long limit:int hash:bytes = FileHash;
```

## Result type

`FileHash`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | long | — | — | No description provided by the pinned schema. |
| limit | int | — | — | No description provided by the pinned schema. |
| hash | bytes | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import FileHash
```

Public access: `miniproto.raw.types.FileHash`.

## Class reference

```python
from miniproto.raw.types import FileHash

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = FileHash
```

## Result family

[`FileHash`](/reference/telegram/types/results/file-hash/)

## Relationships

- Result family: [`FileHash`](/reference/telegram/types/results/file-hash/)
- Accepted by: [`upload.fileCdnRedirect`](/reference/telegram/types/upload/file-cdn-redirect/)
- Returned by: [`upload.getCdnFileHashes`](/reference/telegram/functions/upload/get-cdn-file-hashes/), [`upload.getFileHashes`](/reference/telegram/functions/upload/get-file-hashes/), [`upload.reuploadCdnFile`](/reference/telegram/functions/upload/reupload-cdn-file/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret

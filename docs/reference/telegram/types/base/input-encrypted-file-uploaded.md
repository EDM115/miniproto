---
title: "inputEncryptedFileUploaded"
description: "Telegram type inputEncryptedFileUploaded returning InputEncryptedFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputEncryptedFileUploaded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x64bd0306"
---

## Signature

```tl
inputEncryptedFileUploaded#64bd0306 id:long parts:int md5_checksum:string key_fingerprint:int = InputEncryptedFile;
```

## Result type

`InputEncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| parts | int | — | — |  |
| md5_checksum | string | — | — |  |
| key_fingerprint | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputEncryptedFileUploaded
```

Public access: `miniproto.raw.types.InputEncryptedFileUploaded`.

## Result family

[`InputEncryptedFile`](/reference/telegram/types/results/input-encrypted-file/)

## Relationships

- Result family: [`InputEncryptedFile`](/reference/telegram/types/results/input-encrypted-file/)
- Related constructors: [`inputEncryptedFile`](/reference/telegram/types/base/input-encrypted-file/), [`inputEncryptedFileBigUploaded`](/reference/telegram/types/base/input-encrypted-file-big-uploaded/), [`inputEncryptedFileEmpty`](/reference/telegram/types/base/input-encrypted-file-empty/)
- Accepted by: [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.uploadEncryptedFile()`](/reference/telegram/functions/messages/upload-encrypted-file/)

[Schema sources](/reference/telegram/#provenance)

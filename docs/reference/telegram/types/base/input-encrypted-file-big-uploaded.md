---
title: "inputEncryptedFileBigUploaded"
description: "Telegram type inputEncryptedFileBigUploaded returning InputEncryptedFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputEncryptedFileBigUploaded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2dc173c8"
---

## Signature

```tl
inputEncryptedFileBigUploaded#2dc173c8 id:long parts:int key_fingerprint:int = InputEncryptedFile;
```

## Result type

`InputEncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| parts | int | — | — |  |
| key_fingerprint | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputEncryptedFileBigUploaded
```

Public access: `miniproto.raw.types.InputEncryptedFileBigUploaded`.

## Result family

[`InputEncryptedFile`](/reference/telegram/types/results/input-encrypted-file/)

## Relationships

- Result family: [`InputEncryptedFile`](/reference/telegram/types/results/input-encrypted-file/)
- Related constructors: [`inputEncryptedFile`](/reference/telegram/types/base/input-encrypted-file/), [`inputEncryptedFileEmpty`](/reference/telegram/types/base/input-encrypted-file-empty/), [`inputEncryptedFileUploaded`](/reference/telegram/types/base/input-encrypted-file-uploaded/)
- Accepted by: [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.uploadEncryptedFile()`](/reference/telegram/functions/messages/upload-encrypted-file/)

[Schema sources](/reference/telegram/#provenance)

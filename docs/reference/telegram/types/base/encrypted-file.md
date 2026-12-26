---
title: "encryptedFile"
description: "Telegram type encryptedFile returning EncryptedFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "encryptedFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa8008cd8"
---

## Signature

```tl
encryptedFile#a8008cd8 id:long access_hash:long size:long dc_id:int key_fingerprint:int = EncryptedFile;
```

## Result type

`EncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| size | long | — | — |  |
| dc_id | int | — | — |  |
| key_fingerprint | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedFile
```

Public access: `miniproto.raw.types.EncryptedFile`.

## Result family

[`EncryptedFile`](/reference/telegram/types/results/encrypted-file/)

## Relationships

- Result family: [`EncryptedFile`](/reference/telegram/types/results/encrypted-file/)
- Related constructors: [`encryptedFileEmpty`](/reference/telegram/types/base/encrypted-file-empty/)
- Accepted by: [`encryptedMessage`](/reference/telegram/types/base/encrypted-message/), [`messages.sentEncryptedFile`](/reference/telegram/types/messages/sent-encrypted-file/)
- Returned by: [`messages.uploadEncryptedFile()`](/reference/telegram/functions/messages/upload-encrypted-file/)

[Schema sources](/reference/telegram/#provenance)

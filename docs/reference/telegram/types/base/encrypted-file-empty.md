---
title: "encryptedFileEmpty"
description: "Telegram type encryptedFileEmpty returning EncryptedFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "encryptedFileEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc21f497e"
---

## Signature

```tl
encryptedFileEmpty#c21f497e = EncryptedFile;
```

## Result type

`EncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import EncryptedFileEmpty
```

Public access: `miniproto.raw.types.EncryptedFileEmpty`.

## Result family

[`EncryptedFile`](/reference/telegram/types/results/encrypted-file/)

## Relationships

- Result family: [`EncryptedFile`](/reference/telegram/types/results/encrypted-file/)
- Related constructors: [`encryptedFile`](/reference/telegram/types/base/encrypted-file/)
- Accepted by: [`encryptedMessage`](/reference/telegram/types/base/encrypted-message/), [`messages.sentEncryptedFile`](/reference/telegram/types/messages/sent-encrypted-file/)
- Returned by: [`messages.uploadEncryptedFile()`](/reference/telegram/functions/messages/upload-encrypted-file/)

[Schema sources](/reference/telegram/#provenance)

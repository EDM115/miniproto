---
title: "securePasswordKdfAlgoUnknown"
description: "Telegram type securePasswordKdfAlgoUnknown returning SecurePasswordKdfAlgo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "securePasswordKdfAlgoUnknown"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x004a8537"
---

## Signature

```tl
securePasswordKdfAlgoUnknown#004a8537 = SecurePasswordKdfAlgo;
```

## Result type

`SecurePasswordKdfAlgo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import SecurePasswordKdfAlgoUnknown
```

Public access: `miniproto.raw.types.SecurePasswordKdfAlgoUnknown`.

## Result family

[`SecurePasswordKdfAlgo`](/reference/telegram/types/results/secure-password-kdf-algo/)

## Relationships

- Result family: [`SecurePasswordKdfAlgo`](/reference/telegram/types/results/secure-password-kdf-algo/)
- Related constructors: [`securePasswordKdfAlgoPBKDF2HMACSHA512iter100000`](/reference/telegram/types/base/secure-password-kdf-algo-pbkdf2-hmacsha512iter100000/), [`securePasswordKdfAlgoSHA512`](/reference/telegram/types/base/secure-password-kdf-algo-sha512/)
- Accepted by: [`account.password`](/reference/telegram/types/account/password/), [`secureSecretSettings`](/reference/telegram/types/base/secure-secret-settings/)

[Schema sources](/reference/telegram/#provenance)

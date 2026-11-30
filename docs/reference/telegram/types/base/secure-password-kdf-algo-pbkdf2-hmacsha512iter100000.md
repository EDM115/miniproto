---
title: "securePasswordKdfAlgoPBKDF2HMACSHA512iter100000"
description: "Telegram type securePasswordKdfAlgoPBKDF2HMACSHA512iter100000 returning SecurePasswordKdfAlgo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "securePasswordKdfAlgoPBKDF2HMACSHA512iter100000"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xbbf2dda0"
---

## Signature

```tl
securePasswordKdfAlgoPBKDF2HMACSHA512iter100000#bbf2dda0 salt:bytes = SecurePasswordKdfAlgo;
```

## Result type

`SecurePasswordKdfAlgo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| salt | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecurePasswordKdfAlgoPBKDF2HMACSHA512iter100000
```

Public access: `miniproto.raw.types.SecurePasswordKdfAlgoPBKDF2HMACSHA512iter100000`.

## Result family

[`SecurePasswordKdfAlgo`](/reference/telegram/types/results/secure-password-kdf-algo/)

## Relationships

- Result family: [`SecurePasswordKdfAlgo`](/reference/telegram/types/results/secure-password-kdf-algo/)
- Related constructors: [`securePasswordKdfAlgoSHA512`](/reference/telegram/types/base/secure-password-kdf-algo-sha512/), [`securePasswordKdfAlgoUnknown`](/reference/telegram/types/base/secure-password-kdf-algo-unknown/)
- Accepted by: [`account.password`](/reference/telegram/types/account/password/), [`secureSecretSettings`](/reference/telegram/types/base/secure-secret-settings/)

[Schema sources](/reference/telegram/#provenance)

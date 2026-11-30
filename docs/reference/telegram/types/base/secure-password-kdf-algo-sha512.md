---
title: "securePasswordKdfAlgoSHA512"
description: "Telegram type securePasswordKdfAlgoSHA512 returning SecurePasswordKdfAlgo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "securePasswordKdfAlgoSHA512"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x86471d92"
---

## Signature

```tl
securePasswordKdfAlgoSHA512#86471d92 salt:bytes = SecurePasswordKdfAlgo;
```

## Result type

`SecurePasswordKdfAlgo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| salt | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecurePasswordKdfAlgoSHA512
```

Public access: `miniproto.raw.types.SecurePasswordKdfAlgoSHA512`.

## Result family

[`SecurePasswordKdfAlgo`](/reference/telegram/types/results/secure-password-kdf-algo/)

## Relationships

- Result family: [`SecurePasswordKdfAlgo`](/reference/telegram/types/results/secure-password-kdf-algo/)
- Related constructors: [`securePasswordKdfAlgoPBKDF2HMACSHA512iter100000`](/reference/telegram/types/base/secure-password-kdf-algo-pbkdf2-hmacsha512iter100000/), [`securePasswordKdfAlgoUnknown`](/reference/telegram/types/base/secure-password-kdf-algo-unknown/)
- Accepted by: [`account.password`](/reference/telegram/types/account/password/), [`secureSecretSettings`](/reference/telegram/types/base/secure-secret-settings/)

[Schema sources](/reference/telegram/#provenance)

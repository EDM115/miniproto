---
title: "passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow"
description: "Telegram type passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow returning PasswordKdfAlgo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3a912d4a"
---

## Signature

```tl
passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow#3a912d4a salt1:bytes salt2:bytes g:int p:bytes = PasswordKdfAlgo;
```

## Result type

`PasswordKdfAlgo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| salt1 | bytes | — | — |  |
| salt2 | bytes | — | — |  |
| g | int | — | — |  |
| p | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow
```

Public access: `miniproto.raw.types.PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow`.

## Result family

[`PasswordKdfAlgo`](/reference/telegram/types/results/password-kdf-algo/)

## Relationships

- Result family: [`PasswordKdfAlgo`](/reference/telegram/types/results/password-kdf-algo/)
- Related constructors: [`passwordKdfAlgoUnknown`](/reference/telegram/types/base/password-kdf-algo-unknown/)
- Accepted by: [`account.password`](/reference/telegram/types/account/password/), [`account.passwordInputSettings`](/reference/telegram/types/account/password-input-settings/)

[Schema sources](/reference/telegram/#provenance)

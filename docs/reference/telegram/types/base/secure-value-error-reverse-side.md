---
title: "secureValueErrorReverseSide"
description: "Telegram type secureValueErrorReverseSide returning SecureValueError."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureValueErrorReverseSide"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x868a2aa5"
---

## Signature

```tl
secureValueErrorReverseSide#868a2aa5 type:SecureValueType file_hash:bytes text:string = SecureValueError;
```

## Result type

`SecureValueError`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | SecureValueType | — | — |  |
| file_hash | bytes | — | — |  |
| text | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureValueErrorReverseSide
```

Public access: `miniproto.raw.types.SecureValueErrorReverseSide`.

## Result family

[`SecureValueError`](/reference/telegram/types/results/secure-value-error/)

## Relationships

- Result family: [`SecureValueError`](/reference/telegram/types/results/secure-value-error/)
- Related constructors: [`secureValueError`](/reference/telegram/types/base/secure-value-error/), [`secureValueErrorData`](/reference/telegram/types/base/secure-value-error-data/), [`secureValueErrorFile`](/reference/telegram/types/base/secure-value-error-file/), [`secureValueErrorFiles`](/reference/telegram/types/base/secure-value-error-files/), [`secureValueErrorFrontSide`](/reference/telegram/types/base/secure-value-error-front-side/), [`secureValueErrorSelfie`](/reference/telegram/types/base/secure-value-error-selfie/), [`secureValueErrorTranslationFile`](/reference/telegram/types/base/secure-value-error-translation-file/), [`secureValueErrorTranslationFiles`](/reference/telegram/types/base/secure-value-error-translation-files/)
- Accepted by: [`users.setSecureValueErrors()`](/reference/telegram/functions/users/set-secure-value-errors/), [`account.authorizationForm`](/reference/telegram/types/account/authorization-form/)

[Schema sources](/reference/telegram/#provenance)

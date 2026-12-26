---
title: "secureValueErrorTranslationFile"
description: "Telegram type secureValueErrorTranslationFile returning SecureValueError."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureValueErrorTranslationFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa1144770"
---

## Signature

```tl
secureValueErrorTranslationFile#a1144770 type:SecureValueType file_hash:bytes text:string = SecureValueError;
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
from miniproto.raw.types import SecureValueErrorTranslationFile
```

Public access: `miniproto.raw.types.SecureValueErrorTranslationFile`.

## Result family

[`SecureValueError`](/reference/telegram/types/results/secure-value-error/)

## Relationships

- Result family: [`SecureValueError`](/reference/telegram/types/results/secure-value-error/)
- Related constructors: [`secureValueError`](/reference/telegram/types/base/secure-value-error/), [`secureValueErrorData`](/reference/telegram/types/base/secure-value-error-data/), [`secureValueErrorFile`](/reference/telegram/types/base/secure-value-error-file/), [`secureValueErrorFiles`](/reference/telegram/types/base/secure-value-error-files/), [`secureValueErrorFrontSide`](/reference/telegram/types/base/secure-value-error-front-side/), [`secureValueErrorReverseSide`](/reference/telegram/types/base/secure-value-error-reverse-side/), [`secureValueErrorSelfie`](/reference/telegram/types/base/secure-value-error-selfie/), [`secureValueErrorTranslationFiles`](/reference/telegram/types/base/secure-value-error-translation-files/)
- Accepted by: [`users.setSecureValueErrors()`](/reference/telegram/functions/users/set-secure-value-errors/), [`account.authorizationForm`](/reference/telegram/types/account/authorization-form/)

[Schema sources](/reference/telegram/#provenance)

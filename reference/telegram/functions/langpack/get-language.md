# langpack.getLanguage()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/langpack/get-language/

## Signature

```tl
langpack.getLanguage#6a596502 lang_pack:string lang_code:string = LangPackLanguage;
```

## Result type

`LangPackLanguage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_pack | string | — | — |  |
| lang_code | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import LangpackGetLanguage
```

Public access: `miniproto.raw.functions.LangpackGetLanguage`.

## Result family

[`LangPackLanguage`](https://edm115.github.io/miniproto/reference/telegram/types/results/lang-pack-language.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`LANG_CODE_NOT_SUPPORTED`](https://edm115.github.io/miniproto/reference/telegram/errors/lang-code-not-supported.md) | The specified language code is not supported. |
| 400 | [`LANG_PACK_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/lang-pack-invalid.md) | The provided language pack is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`LangPackLanguage`](https://edm115.github.io/miniproto/reference/telegram/types/results/lang-pack-language.md)
Known selected constructors: [`langPackLanguage`](https://edm115.github.io/miniproto/reference/telegram/types/base/lang-pack-language.md)

## Related methods

[`langpack.getLanguages()`](https://edm115.github.io/miniproto/reference/telegram/functions/langpack/get-languages.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# langpack.getLangPack()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/langpack/get-lang-pack/

## Signature

```tl
langpack.getLangPack#f2f2330a lang_pack:string lang_code:string = LangPackDifference;
```

## Result type

`LangPackDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_pack | string | — | — |  |
| lang_code | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import LangpackGetLangPack
```

Public access: `miniproto.raw.functions.LangpackGetLangPack`.

## Result family

[`LangPackDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/lang-pack-difference.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`LANGUAGE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/language-invalid.md) | The specified lang_code is invalid. |
| 400 | [`LANG_CODE_NOT_SUPPORTED`](https://edm115.github.io/miniproto/reference/telegram/errors/lang-code-not-supported.md) | The specified language code is not supported. |
| 400 | [`LANG_PACK_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/lang-pack-invalid.md) | The provided language pack is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`LangPackDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/lang-pack-difference.md)
Known selected constructors: [`langPackDifference`](https://edm115.github.io/miniproto/reference/telegram/types/base/lang-pack-difference.md)

## Related methods

[`langpack.getDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/langpack/get-difference.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

---
title: "langpack.getLangPack"
description: "Telegram function langpack.getLangPack() returning LangPackDifference."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "langpack.getLangPack"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "langpack"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf2f2330a"
---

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

[`LangPackDifference`](/reference/telegram/types/results/lang-pack-difference/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`LANGUAGE_INVALID`](/reference/telegram/errors/language-invalid/) | The specified lang_code is invalid. |
| 400 | [`LANG_CODE_NOT_SUPPORTED`](/reference/telegram/errors/lang-code-not-supported/) | The specified language code is not supported. |
| 400 | [`LANG_PACK_INVALID`](/reference/telegram/errors/lang-pack-invalid/) | The provided language pack is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`LangPackDifference`](/reference/telegram/types/results/lang-pack-difference/)
Known selected constructors: [`langPackDifference`](/reference/telegram/types/base/lang-pack-difference/)

## Related methods

[`langpack.getDifference()`](/reference/telegram/functions/langpack/get-difference/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)

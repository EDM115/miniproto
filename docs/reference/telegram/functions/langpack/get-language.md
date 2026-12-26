---
title: "langpack.getLanguage"
description: "Telegram function langpack.getLanguage() returning LangPackLanguage."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "langpack.getLanguage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "langpack"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6a596502"
---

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

[`LangPackLanguage`](/reference/telegram/types/results/lang-pack-language/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`LANG_CODE_NOT_SUPPORTED`](/reference/telegram/errors/lang-code-not-supported/) | The specified language code is not supported. |
| 400 | [`LANG_PACK_INVALID`](/reference/telegram/errors/lang-pack-invalid/) | The provided language pack is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`LangPackLanguage`](/reference/telegram/types/results/lang-pack-language/)
Known selected constructors: [`langPackLanguage`](/reference/telegram/types/base/lang-pack-language/)

## Related methods

[`langpack.getLanguages()`](/reference/telegram/functions/langpack/get-languages/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)

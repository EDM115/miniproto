---
title: "langpack.getDifference"
description: "Telegram function langpack.getDifference() returning LangPackDifference."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "langpack.getDifference"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "langpack"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcd984aa5"
---

## Signature

```tl
langpack.getDifference#cd984aa5 lang_pack:string lang_code:string from_version:int = LangPackDifference;
```

## Result type

`LangPackDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_pack | string | — | — |  |
| lang_code | string | — | — |  |
| from_version | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import LangpackGetDifference
```

Public access: `miniproto.raw.functions.LangpackGetDifference`.

## Result family

[`LangPackDifference`](/reference/telegram/types/results/lang-pack-difference/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`LANG_PACK_INVALID`](/reference/telegram/errors/lang-pack-invalid/) | The provided language pack is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`LangPackDifference`](/reference/telegram/types/results/lang-pack-difference/)
Known selected constructors: [`langPackDifference`](/reference/telegram/types/base/lang-pack-difference/)

## Related methods

[`langpack.getLangPack()`](/reference/telegram/functions/langpack/get-lang-pack/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)

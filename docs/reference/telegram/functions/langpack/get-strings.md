---
title: "langpack.getStrings"
description: "Telegram function langpack.getStrings() returning Vector<LangPackString>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "langpack.getStrings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "langpack"
layer: 238
schema_source: "tdlib"
constructor_id: "0xefea3803"
---

## Signature

```tl
langpack.getStrings#efea3803 lang_pack:string lang_code:string keys:Vector<string> = Vector<LangPackString>;
```

## Result type

`Vector<LangPackString>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_pack | string | — | — |  |
| lang_code | string | — | — |  |
| keys | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import LangpackGetStrings
```

Public access: `miniproto.raw.functions.LangpackGetStrings`.

## Result family

[`LangPackString`](/reference/telegram/types/results/lang-pack-string/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`LANG_CODE_NOT_SUPPORTED`](/reference/telegram/errors/lang-code-not-supported/) | The specified language code is not supported. |
| 400 | [`LANG_PACK_INVALID`](/reference/telegram/errors/lang-pack-invalid/) | The provided language pack is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`LangPackString`](/reference/telegram/types/results/lang-pack-string/)
Known selected constructors: [`langPackString`](/reference/telegram/types/base/lang-pack-string/), [`langPackStringDeleted`](/reference/telegram/types/base/lang-pack-string-deleted/), [`langPackStringPluralized`](/reference/telegram/types/base/lang-pack-string-pluralized/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)

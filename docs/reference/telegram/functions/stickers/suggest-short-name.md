---
title: "stickers.suggestShortName"
description: "Telegram function stickers.suggestShortName() returning stickers.SuggestedShortName."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "stickers.suggestShortName"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stickers"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4dafc503"
---

## Signature

```tl
stickers.suggestShortName#4dafc503 title:string = stickers.SuggestedShortName;
```

## Result type

`stickers.SuggestedShortName`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import StickersSuggestShortName
```

Public access: `miniproto.raw.functions.StickersSuggestShortName`.

## Result family

[`stickers.SuggestedShortName`](/reference/telegram/types/results/stickers-suggested-short-name/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`TITLE_INVALID`](/reference/telegram/errors/title-invalid/) | The specified stickerpack title is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`stickers.SuggestedShortName`](/reference/telegram/types/results/stickers-suggested-short-name/)
Known selected constructors: [`stickers.suggestedShortName`](/reference/telegram/types/stickers/suggested-short-name/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

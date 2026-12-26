---
title: "account.getThemes"
description: "Telegram function account.getThemes() returning account.Themes."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getThemes"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7206e458"
---

## Signature

```tl
account.getThemes#7206e458 format:string hash:long = account.Themes;
```

## Result type

`account.Themes`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| format | string | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetThemes
```

Public access: `miniproto.raw.functions.AccountGetThemes`.

## Result family

[`account.Themes`](/reference/telegram/types/results/account-themes/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.Themes`](/reference/telegram/types/results/account-themes/)
Known selected constructors: [`account.themes`](/reference/telegram/types/account/themes/), [`account.themesNotModified`](/reference/telegram/types/account/themes-not-modified/)

## Related methods

[`account.getChatThemes()`](/reference/telegram/functions/account/get-chat-themes/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

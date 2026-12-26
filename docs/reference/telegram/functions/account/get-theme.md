---
title: "account.getTheme"
description: "Telegram function account.getTheme() returning Theme."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getTheme"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3a5869ec"
---

## Signature

```tl
account.getTheme#3a5869ec format:string theme:InputTheme = Theme;
```

## Result type

`Theme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| format | string | — | — |  |
| theme | InputTheme | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetTheme
```

Public access: `miniproto.raw.functions.AccountGetTheme`.

## Result family

[`Theme`](/reference/telegram/types/results/theme/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`THEME_FORMAT_INVALID`](/reference/telegram/errors/theme-format-invalid/) | Invalid theme format provided. |
| 400 | [`THEME_INVALID`](/reference/telegram/errors/theme-invalid/) | Invalid theme provided. |
| 400 | [`THEME_SLUG_INVALID`](/reference/telegram/errors/theme-slug-invalid/) | The specified theme slug is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputTheme`](/reference/telegram/types/results/input-theme/)
Known selected constructors: [`inputTheme`](/reference/telegram/types/base/input-theme/), [`inputThemeSlug`](/reference/telegram/types/base/input-theme-slug/)

## Returned types

[`Theme`](/reference/telegram/types/results/theme/)
Known selected constructors: [`theme`](/reference/telegram/types/base/theme/)

## Related methods

[`account.createTheme()`](/reference/telegram/functions/account/create-theme/), [`account.installTheme()`](/reference/telegram/functions/account/install-theme/), [`account.saveTheme()`](/reference/telegram/functions/account/save-theme/), [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

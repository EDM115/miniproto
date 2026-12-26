---
title: "account.getAutoDownloadSettings"
description: "Telegram function account.getAutoDownloadSettings() returning account.AutoDownloadSettings."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getAutoDownloadSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x56da0b3f"
---

## Signature

```tl
account.getAutoDownloadSettings#56da0b3f = account.AutoDownloadSettings;
```

## Result type

`account.AutoDownloadSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountGetAutoDownloadSettings
```

Public access: `miniproto.raw.functions.AccountGetAutoDownloadSettings`.

## Result family

[`account.AutoDownloadSettings`](/reference/telegram/types/results/account-auto-download-settings/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.AutoDownloadSettings`](/reference/telegram/types/results/account-auto-download-settings/)
Known selected constructors: [`account.autoDownloadSettings`](/reference/telegram/types/account/auto-download-settings/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

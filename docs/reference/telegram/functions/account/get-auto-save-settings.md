---
title: "account.getAutoSaveSettings"
description: "Telegram function account.getAutoSaveSettings() returning account.AutoSaveSettings."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getAutoSaveSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xadcbbcda"
---

## Signature

```tl
account.getAutoSaveSettings#adcbbcda = account.AutoSaveSettings;
```

## Result type

`account.AutoSaveSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountGetAutoSaveSettings
```

Public access: `miniproto.raw.functions.AccountGetAutoSaveSettings`.

## Result family

[`account.AutoSaveSettings`](/reference/telegram/types/results/account-auto-save-settings/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.AutoSaveSettings`](/reference/telegram/types/results/account-auto-save-settings/)
Known selected constructors: [`account.autoSaveSettings`](/reference/telegram/types/account/auto-save-settings/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

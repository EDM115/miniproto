---
title: "account.getContentSettings"
description: "Telegram function account.getContentSettings() returning account.ContentSettings."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getContentSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8b9b4dae"
---

## Signature

```tl
account.getContentSettings#8b9b4dae = account.ContentSettings;
```

## Result type

`account.ContentSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountGetContentSettings
```

Public access: `miniproto.raw.functions.AccountGetContentSettings`.

## Result family

[`account.ContentSettings`](/reference/telegram/types/results/account-content-settings/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.ContentSettings`](/reference/telegram/types/results/account-content-settings/)
Known selected constructors: [`account.contentSettings`](/reference/telegram/types/account/content-settings/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

---
title: "account.getReactionsNotifySettings"
description: "Telegram function account.getReactionsNotifySettings() returning ReactionsNotifySettings."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getReactionsNotifySettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x06dd654c"
---

## Signature

```tl
account.getReactionsNotifySettings#06dd654c = ReactionsNotifySettings;
```

## Result type

`ReactionsNotifySettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountGetReactionsNotifySettings
```

Public access: `miniproto.raw.functions.AccountGetReactionsNotifySettings`.

## Result family

[`ReactionsNotifySettings`](/reference/telegram/types/results/reactions-notify-settings/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`ReactionsNotifySettings`](/reference/telegram/types/results/reactions-notify-settings/)
Known selected constructors: [`reactionsNotifySettings`](/reference/telegram/types/base/reactions-notify-settings/)

## Related methods

[`account.setReactionsNotifySettings()`](/reference/telegram/functions/account/set-reactions-notify-settings/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

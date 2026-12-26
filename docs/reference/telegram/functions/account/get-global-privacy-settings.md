---
title: "account.getGlobalPrivacySettings"
description: "Telegram function account.getGlobalPrivacySettings() returning GlobalPrivacySettings."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getGlobalPrivacySettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeb2b4cf6"
---

## Signature

```tl
account.getGlobalPrivacySettings#eb2b4cf6 = GlobalPrivacySettings;
```

## Result type

`GlobalPrivacySettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountGetGlobalPrivacySettings
```

Public access: `miniproto.raw.functions.AccountGetGlobalPrivacySettings`.

## Result family

[`GlobalPrivacySettings`](/reference/telegram/types/results/global-privacy-settings/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`GlobalPrivacySettings`](/reference/telegram/types/results/global-privacy-settings/)
Known selected constructors: [`globalPrivacySettings`](/reference/telegram/types/base/global-privacy-settings/)

## Related methods

[`account.setGlobalPrivacySettings()`](/reference/telegram/functions/account/set-global-privacy-settings/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

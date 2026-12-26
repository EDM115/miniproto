---
title: "account.getWallPapers"
description: "Telegram function account.getWallPapers() returning account.WallPapers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getWallPapers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x07967d36"
---

## Signature

```tl
account.getWallPapers#07967d36 hash:long = account.WallPapers;
```

## Result type

`account.WallPapers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetWallPapers
```

Public access: `miniproto.raw.functions.AccountGetWallPapers`.

## Result family

[`account.WallPapers`](/reference/telegram/types/results/account-wall-papers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.WallPapers`](/reference/telegram/types/results/account-wall-papers/)
Known selected constructors: [`account.wallPapers`](/reference/telegram/types/account/wall-papers/), [`account.wallPapersNotModified`](/reference/telegram/types/account/wall-papers-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

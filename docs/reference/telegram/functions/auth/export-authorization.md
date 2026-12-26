---
title: "auth.exportAuthorization"
description: "Telegram function auth.exportAuthorization() returning auth.ExportedAuthorization."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.exportAuthorization"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe5bfffcd"
---

## Signature

```tl
auth.exportAuthorization#e5bfffcd dc_id:int = auth.ExportedAuthorization;
```

## Result type

`auth.ExportedAuthorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthExportAuthorization
```

Public access: `miniproto.raw.functions.AuthExportAuthorization`.

## Result family

[`auth.ExportedAuthorization`](/reference/telegram/types/results/auth-exported-authorization/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`DC_ID_INVALID`](/reference/telegram/errors/dc-id-invalid/) | The provided DC ID is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.ExportedAuthorization`](/reference/telegram/types/results/auth-exported-authorization/)
Known selected constructors: [`auth.exportedAuthorization`](/reference/telegram/types/auth/exported-authorization/)

[Schema sources](/reference/telegram/#provenance)

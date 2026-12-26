---
title: "smsjobs.getStatus"
description: "Telegram function smsjobs.getStatus() returning smsjobs.Status."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "smsjobs.getStatus"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "smsjobs"
layer: 238
schema_source: "tdlib"
constructor_id: "0x10a698e8"
---

## Signature

```tl
smsjobs.getStatus#10a698e8 = smsjobs.Status;
```

## Result type

`smsjobs.Status`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import SmsjobsGetStatus
```

Public access: `miniproto.raw.functions.SmsjobsGetStatus`.

## Result family

[`smsjobs.Status`](/reference/telegram/types/results/smsjobs-status/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`NOT_JOINED`](/reference/telegram/errors/not-joined/) | The current user hasn't joined the Peer-to-Peer Login Program. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`smsjobs.Status`](/reference/telegram/types/results/smsjobs-status/)
Known selected constructors: [`smsjobs.status`](/reference/telegram/types/smsjobs/status/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

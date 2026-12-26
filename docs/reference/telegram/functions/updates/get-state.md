---
title: "updates.getState"
description: "Telegram function updates.getState() returning updates.State."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "updates.getState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "updates"
layer: 238
schema_source: "tdlib"
constructor_id: "0xedd4882a"
---

## Signature

```tl
updates.getState#edd4882a = updates.State;
```

## Result type

`updates.State`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import UpdatesGetState
```

Public access: `miniproto.raw.functions.UpdatesGetState`.

## Result family

[`updates.State`](/reference/telegram/types/results/updates-state/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`updates.State`](/reference/telegram/types/results/updates-state/)
Known selected constructors: [`updates.state`](/reference/telegram/types/updates/state/)

[Schema sources](/reference/telegram/#provenance)

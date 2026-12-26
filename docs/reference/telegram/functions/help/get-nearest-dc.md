---
title: "help.getNearestDc"
description: "Telegram function help.getNearestDc() returning NearestDc."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "help.getNearestDc"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1fb33026"
---

## Signature

```tl
help.getNearestDc#1fb33026 = NearestDc;
```

## Result type

`NearestDc`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import HelpGetNearestDc
```

Public access: `miniproto.raw.functions.HelpGetNearestDc`.

## Result family

[`NearestDc`](/reference/telegram/types/results/nearest-dc/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`NearestDc`](/reference/telegram/types/results/nearest-dc/)
Known selected constructors: [`nearestDc`](/reference/telegram/types/base/nearest-dc/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)

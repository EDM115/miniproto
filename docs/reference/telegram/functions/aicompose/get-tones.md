---
title: "aicompose.getTones"
description: "Telegram function aicompose.getTones() returning aicompose.Tones."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "aicompose.getTones"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "aicompose"
layer: 238
schema_source: "tdlib"
constructor_id: "0xabd59201"
---

## Signature

```tl
aicompose.getTones#abd59201 hash:long = aicompose.Tones;
```

## Result type

`aicompose.Tones`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AicomposeGetTones
```

Public access: `miniproto.raw.functions.AicomposeGetTones`.

## Result family

[`aicompose.Tones`](/reference/telegram/types/results/aicompose-tones/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`aicompose.Tones`](/reference/telegram/types/results/aicompose-tones/)
Known selected constructors: [`aicompose.tones`](/reference/telegram/types/aicompose/tones/), [`aicompose.tonesNotModified`](/reference/telegram/types/aicompose/tones-not-modified/)

## Related methods

[`aicompose.getTone()`](/reference/telegram/functions/aicompose/get-tone/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

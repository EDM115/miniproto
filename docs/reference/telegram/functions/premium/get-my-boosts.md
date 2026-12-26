---
title: "premium.getMyBoosts"
description: "Telegram function premium.getMyBoosts() returning premium.MyBoosts."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "premium.getMyBoosts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "premium"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0be77b4a"
---

## Signature

```tl
premium.getMyBoosts#0be77b4a = premium.MyBoosts;
```

## Result type

`premium.MyBoosts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import PremiumGetMyBoosts
```

Public access: `miniproto.raw.functions.PremiumGetMyBoosts`.

## Result family

[`premium.MyBoosts`](/reference/telegram/types/results/premium-my-boosts/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`premium.MyBoosts`](/reference/telegram/types/results/premium-my-boosts/)
Known selected constructors: [`premium.myBoosts`](/reference/telegram/types/premium/my-boosts/)

## Related methods

[`premium.applyBoost()`](/reference/telegram/functions/premium/apply-boost/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

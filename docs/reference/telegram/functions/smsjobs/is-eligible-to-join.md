---
title: "smsjobs.isEligibleToJoin"
description: "Telegram function smsjobs.isEligibleToJoin() returning smsjobs.EligibilityToJoin."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "smsjobs.isEligibleToJoin"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "smsjobs"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0edc39d0"
---

## Signature

```tl
smsjobs.isEligibleToJoin#0edc39d0 = smsjobs.EligibilityToJoin;
```

## Result type

`smsjobs.EligibilityToJoin`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import SmsjobsIsEligibleToJoin
```

Public access: `miniproto.raw.functions.SmsjobsIsEligibleToJoin`.

## Result family

[`smsjobs.EligibilityToJoin`](/reference/telegram/types/results/smsjobs-eligibility-to-join/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`NOT_ELIGIBLE`](/reference/telegram/errors/not-eligible-403/) | The current user is not eligible to join the Peer-to-Peer Login Program. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`smsjobs.EligibilityToJoin`](/reference/telegram/types/results/smsjobs-eligibility-to-join/)
Known selected constructors: [`smsjobs.eligibleToJoin`](/reference/telegram/types/smsjobs/eligible-to-join/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)

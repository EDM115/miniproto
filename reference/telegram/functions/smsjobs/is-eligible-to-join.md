# smsjobs.isEligibleToJoin()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/smsjobs/is-eligible-to-join/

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

[`smsjobs.EligibilityToJoin`](https://edm115.github.io/miniproto/reference/telegram/types/results/smsjobs-eligibility-to-join.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`NOT_ELIGIBLE`](https://edm115.github.io/miniproto/reference/telegram/errors/not-eligible-403.md) | The current user is not eligible to join the Peer-to-Peer Login Program. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`smsjobs.EligibilityToJoin`](https://edm115.github.io/miniproto/reference/telegram/types/results/smsjobs-eligibility-to-join.md)
Known selected constructors: [`smsjobs.eligibleToJoin`](https://edm115.github.io/miniproto/reference/telegram/types/smsjobs/eligible-to-join.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

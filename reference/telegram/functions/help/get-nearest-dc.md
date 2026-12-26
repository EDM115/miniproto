# help.getNearestDc()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-nearest-dc/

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

[`NearestDc`](https://edm115.github.io/miniproto/reference/telegram/types/results/nearest-dc.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`NearestDc`](https://edm115.github.io/miniproto/reference/telegram/types/results/nearest-dc.md)
Known selected constructors: [`nearestDc`](https://edm115.github.io/miniproto/reference/telegram/types/base/nearest-dc.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

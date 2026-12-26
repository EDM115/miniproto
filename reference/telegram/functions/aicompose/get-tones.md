# aicompose.getTones()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tones/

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

[`aicompose.Tones`](https://edm115.github.io/miniproto/reference/telegram/types/results/aicompose-tones.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`aicompose.Tones`](https://edm115.github.io/miniproto/reference/telegram/types/results/aicompose-tones.md)
Known selected constructors: [`aicompose.tones`](https://edm115.github.io/miniproto/reference/telegram/types/aicompose/tones.md), [`aicompose.tonesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/aicompose/tones-not-modified.md)

## Related methods

[`aicompose.getTone()`](https://edm115.github.io/miniproto/reference/telegram/functions/aicompose/get-tone.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

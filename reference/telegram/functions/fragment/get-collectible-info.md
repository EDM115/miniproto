# fragment.getCollectibleInfo()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/fragment/get-collectible-info/

## Signature

```tl
fragment.getCollectibleInfo#be1e85ba collectible:InputCollectible = fragment.CollectibleInfo;
```

## Result type

`fragment.CollectibleInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| collectible | InputCollectible | — | — |  |

## Python binding

```python
from miniproto.raw.functions import FragmentGetCollectibleInfo
```

Public access: `miniproto.raw.functions.FragmentGetCollectibleInfo`.

## Result family

[`fragment.CollectibleInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/fragment-collectible-info.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`COLLECTIBLE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/collectible-invalid.md) | The specified collectible is invalid. |
| 400 | [`COLLECTIBLE_NOT_FOUND`](https://edm115.github.io/miniproto/reference/telegram/errors/collectible-not-found.md) | The specified collectible could not be found. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputCollectible`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-collectible.md)
Known selected constructors: [`inputCollectiblePhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-collectible-phone.md), [`inputCollectibleUsername`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-collectible-username.md)

## Returned types

[`fragment.CollectibleInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/fragment-collectible-info.md)
Known selected constructors: [`fragment.collectibleInfo`](https://edm115.github.io/miniproto/reference/telegram/types/fragment/collectible-info.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

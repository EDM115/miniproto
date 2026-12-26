# help.getDeepLinkInfo()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-deep-link-info/

## Signature

```tl
help.getDeepLinkInfo#3fedc75f path:string = help.DeepLinkInfo;
```

## Result type

`help.DeepLinkInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| path | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetDeepLinkInfo
```

Public access: `miniproto.raw.functions.HelpGetDeepLinkInfo`.

## Result family

[`help.DeepLinkInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-deep-link-info.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.DeepLinkInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-deep-link-info.md)
Known selected constructors: [`help.deepLinkInfo`](https://edm115.github.io/miniproto/reference/telegram/types/help/deep-link-info.md), [`help.deepLinkInfoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/help/deep-link-info-empty.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

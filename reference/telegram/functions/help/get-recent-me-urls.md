# help.getRecentMeUrls()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-recent-me-urls/

## Signature

```tl
help.getRecentMeUrls#3dc0f114 referer:string = help.RecentMeUrls;
```

## Result type

`help.RecentMeUrls`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| referer | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetRecentMeUrls
```

Public access: `miniproto.raw.functions.HelpGetRecentMeUrls`.

## Result family

[`help.RecentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-recent-me-urls.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.RecentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-recent-me-urls.md)
Known selected constructors: [`help.recentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/help/recent-me-urls.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# account.resolveBusinessChatLink()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/resolve-business-chat-link/

## Signature

```tl
account.resolveBusinessChatLink#5492e5ee slug:string = account.ResolvedBusinessChatLinks;
```

## Result type

`account.ResolvedBusinessChatLinks`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountResolveBusinessChatLink
```

Public access: `miniproto.raw.functions.AccountResolveBusinessChatLink`.

## Result family

[`account.ResolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-resolved-business-chat-links.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHATLINK_SLUG_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/chatlink-slug-empty.md) | The specified slug is empty. |
| 400 | [`CHATLINK_SLUG_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/chatlink-slug-expired.md) | The specified [business chat link](https://core.telegram.org/api/business#business-chat-links) has expired. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.ResolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-resolved-business-chat-links.md)
Known selected constructors: [`account.resolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/resolved-business-chat-links.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

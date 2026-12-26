# account.createBusinessChatLink()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/create-business-chat-link/

## Signature

```tl
account.createBusinessChatLink#8851e68e link:InputBusinessChatLink = BusinessChatLink;
```

## Result type

`BusinessChatLink`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| link | InputBusinessChatLink | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountCreateBusinessChatLink
```

Public access: `miniproto.raw.functions.AccountCreateBusinessChatLink`.

## Result family

[`BusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-chat-link.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHATLINKS_TOO_MUCH`](https://edm115.github.io/miniproto/reference/telegram/errors/chatlinks-too-much.md) | Too many [business chat links](https://core.telegram.org/api/business#business-chat-links) were created, please delete some older links. |
| 400 | [`DOCUMENT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/document-invalid.md) | The specified document is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`PREMIUM_ACCOUNT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/premium-account-required-403.md) | A premium account is required to execute this action. |

## Accepted types

[`InputBusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-chat-link.md)
Known selected constructors: [`inputBusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-business-chat-link.md)

## Returned types

[`BusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-chat-link.md)
Known selected constructors: [`businessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/base/business-chat-link.md)

## Related methods

[`account.editBusinessChatLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/edit-business-chat-link.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

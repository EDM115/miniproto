# help.getInviteText()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-invite-text/

## Signature

```tl
help.getInviteText#4d392343 = help.InviteText;
```

## Result type

`help.InviteText`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import HelpGetInviteText
```

Public access: `miniproto.raw.functions.HelpGetInviteText`.

## Result family

[`help.InviteText`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-invite-text.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.InviteText`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-invite-text.md)
Known selected constructors: [`help.inviteText`](https://edm115.github.io/miniproto/reference/telegram/types/help/invite-text.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

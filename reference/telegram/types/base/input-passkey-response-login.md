# inputPasskeyResponseLogin

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-response-login/

## Signature

```tl
inputPasskeyResponseLogin#c31fc14a client_data:DataJSON authenticator_data:bytes signature:bytes user_handle:string = InputPasskeyResponse;
```

## Result type

`InputPasskeyResponse`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| client_data | DataJSON | — | — |  |
| authenticator_data | bytes | — | — |  |
| signature | bytes | — | — |  |
| user_handle | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPasskeyResponseLogin
```

Public access: `miniproto.raw.types.InputPasskeyResponseLogin`.

## Result family

[`InputPasskeyResponse`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-passkey-response.md)

## Relationships

- Result family: [`InputPasskeyResponse`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-passkey-response.md)
- Related constructors: [`inputPasskeyResponseRegister`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-response-register.md)
- Accepted by: [`inputPasskeyCredentialPublicKey`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-credential-public-key.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

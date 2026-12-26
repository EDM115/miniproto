# inputPasskeyCredentialPublicKey

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-credential-public-key/

## Signature

```tl
inputPasskeyCredentialPublicKey#3c27b78f id:string raw_id:string response:InputPasskeyResponse = InputPasskeyCredential;
```

## Result type

`InputPasskeyCredential`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| raw_id | string | — | — |  |
| response | InputPasskeyResponse | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPasskeyCredentialPublicKey
```

Public access: `miniproto.raw.types.InputPasskeyCredentialPublicKey`.

## Result family

[`InputPasskeyCredential`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-passkey-credential.md)

## Relationships

- Result family: [`InputPasskeyCredential`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-passkey-credential.md)
- Accepted by: [`account.registerPasskey()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/register-passkey.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

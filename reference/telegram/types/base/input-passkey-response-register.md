# inputPasskeyResponseRegister

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-response-register/

## Signature

```tl
inputPasskeyResponseRegister#3e63935c client_data:DataJSON attestation_data:bytes = InputPasskeyResponse;
```

## Result type

`InputPasskeyResponse`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| client_data | DataJSON | — | — |  |
| attestation_data | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPasskeyResponseRegister
```

Public access: `miniproto.raw.types.InputPasskeyResponseRegister`.

## Result family

[`InputPasskeyResponse`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-passkey-response.md)

## Relationships

- Result family: [`InputPasskeyResponse`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-passkey-response.md)
- Related constructors: [`inputPasskeyResponseLogin`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-response-login.md)
- Accepted by: [`inputPasskeyCredentialPublicKey`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-credential-public-key.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

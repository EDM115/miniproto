# inputTonConnectOauthSession

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-ton-connect-oauth-session/

## Signature

```tl
inputTonConnectOauthSession#629f66ce session_id:long challenge_answer:bytes body:bytes proof:WalletOwnershipProof = InputTonConnectOauthSession;
```

## Result type

`InputTonConnectOauthSession`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| session_id | long | — | — |  |
| challenge_answer | bytes | — | — |  |
| body | bytes | — | — |  |
| proof | WalletOwnershipProof | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputTonConnectOauthSession
```

Public access: `miniproto.raw.types.InputTonConnectOauthSession`.

## Result family

[`InputTonConnectOauthSession`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ton-connect-oauth-session.md)

## Relationships

- Result family: [`InputTonConnectOauthSession`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-ton-connect-oauth-session.md)
- Accepted by: [`messages.acceptUrlAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-url-auth.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

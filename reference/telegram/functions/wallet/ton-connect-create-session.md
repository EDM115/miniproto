# wallet.tonConnectCreateSession()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/ton-connect-create-session/

## Signature

```tl
wallet.tonConnectCreateSession#cc931046 dapp_client_id:string manifest_url:string = TonConnectSession;
```

## Result type

`TonConnectSession`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dapp_client_id | string | — | — |  |
| manifest_url | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletTonConnectCreateSession
```

Public access: `miniproto.raw.functions.WalletTonConnectCreateSession`.

## Result family

[`TonConnectSession`](https://edm115.github.io/miniproto/reference/telegram/types/results/ton-connect-session.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`TonConnectSession`](https://edm115.github.io/miniproto/reference/telegram/types/results/ton-connect-session.md)
Known selected constructors: [`tonConnectSession`](https://edm115.github.io/miniproto/reference/telegram/types/base/ton-connect-session.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

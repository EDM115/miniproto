# wallet.proofChallenge

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/proof-challenge/

## Signature

```tl
wallet.proofChallenge#99e41707 payload:string expires:int domain:string = wallet.ProofChallenge;
```

## Result type

`wallet.ProofChallenge`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| payload | string | — | — |  |
| expires | int | — | — |  |
| domain | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletProofChallenge
```

Public access: `miniproto.raw.types.WalletProofChallenge`.

## Result family

[`wallet.ProofChallenge`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-proof-challenge.md)

## Relationships

- Result family: [`wallet.ProofChallenge`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-proof-challenge.md)
- Returned by: [`wallet.getProofChallenge()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-proof-challenge.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

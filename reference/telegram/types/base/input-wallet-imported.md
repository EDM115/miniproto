# inputWalletImported

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-wallet-imported/

## Signature

```tl
inputWalletImported#66a66a3b flags:# public_key:bytes anchor_public_key:flags.0?bytes proof:WalletOwnershipProof = InputWalletReplacement;
```

## Result type

`InputWalletReplacement`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| public_key | bytes | — | — |  |
| anchor_public_key | flags.0?bytes | flags.0 | — |  |
| proof | WalletOwnershipProof | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| anchor_public_key | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputWalletImported
```

Public access: `miniproto.raw.types.InputWalletImported`.

## Result family

[`InputWalletReplacement`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-wallet-replacement.md)

## Relationships

- Result family: [`InputWalletReplacement`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-wallet-replacement.md)
- Related constructors: [`inputWalletNew`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wallet-new.md)
- Accepted by: [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

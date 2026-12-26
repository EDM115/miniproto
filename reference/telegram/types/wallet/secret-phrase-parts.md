# wallet.secretPhraseParts

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/secret-phrase-parts/

## Signature

```tl
wallet.secretPhraseParts#e6d0ef01 token:string dcs:Vector<int> = wallet.SecretPhraseParts;
```

## Result type

`wallet.SecretPhraseParts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |
| dcs | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletSecretPhraseParts
```

Public access: `miniproto.raw.types.WalletSecretPhraseParts`.

## Result family

[`wallet.SecretPhraseParts`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-secret-phrase-parts.md)

## Relationships

- Result family: [`wallet.SecretPhraseParts`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-secret-phrase-parts.md)
- Returned by: [`wallet.exportSecretPhrase()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/export-secret-phrase.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# wallet.fetchEncryptedSecretPhrasePart()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/fetch-encrypted-secret-phrase-part/

## Signature

```tl
wallet.fetchEncryptedSecretPhrasePart#f53925cf token:string public_key:bytes = wallet.EncryptedSecretPhrasePart;
```

## Result type

`wallet.EncryptedSecretPhrasePart`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |
| public_key | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletFetchEncryptedSecretPhrasePart
```

Public access: `miniproto.raw.functions.WalletFetchEncryptedSecretPhrasePart`.

## Result family

[`wallet.EncryptedSecretPhrasePart`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-encrypted-secret-phrase-part.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.EncryptedSecretPhrasePart`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-encrypted-secret-phrase-part.md)
Known selected constructors: [`wallet.encryptedSecretPhrasePart`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/encrypted-secret-phrase-part.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# account.savedRingtones

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/saved-ringtones/

## Signature

```tl
account.savedRingtones#c1e92cc5 hash:long ringtones:Vector<Document> = account.SavedRingtones;
```

## Result type

`account.SavedRingtones`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| ringtones | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountSavedRingtones
```

Public access: `miniproto.raw.types.AccountSavedRingtones`.

## Result family

[`account.SavedRingtones`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-saved-ringtones.md)

## Relationships

- Result family: [`account.SavedRingtones`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-saved-ringtones.md)
- Related constructors: [`account.savedRingtonesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/saved-ringtones-not-modified.md)
- Returned by: [`account.getSavedRingtones()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-saved-ringtones.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# passkey

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/passkey/

## Signature

```tl
passkey#98613ebf flags:# id:string name:string date:int software_emoji_id:flags.0?long last_usage_date:flags.1?int = Passkey;
```

## Result type

`Passkey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | string | — | — |  |
| name | string | — | — |  |
| date | int | — | — |  |
| software_emoji_id | flags.0?long | flags.0 | — |  |
| last_usage_date | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| software_emoji_id | 0 | Controlled by `flags`; present when this bit is set. |
| last_usage_date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Passkey
```

Public access: `miniproto.raw.types.Passkey`.

## Result family

[`Passkey`](https://edm115.github.io/miniproto/reference/telegram/types/results/passkey.md)

## Relationships

- Result family: [`Passkey`](https://edm115.github.io/miniproto/reference/telegram/types/results/passkey.md)
- Accepted by: [`account.passkeys`](https://edm115.github.io/miniproto/reference/telegram/types/account/passkeys.md)
- Returned by: [`account.registerPasskey()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/register-passkey.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

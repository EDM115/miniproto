# account.simBindState

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/sim-bind-state/

## Signature

```tl
account.simBindState#0ea80490 flags:# bound:flags.0?true primary:flags.1?true weak:flags.2?true required:flags.4?true restricted:flags.5?true until_date:flags.3?int = account.SimBindState;
```

## Result type

`account.SimBindState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bound | flags.0?true | flags.0 | — |  |
| primary | flags.1?true | flags.1 | — |  |
| weak | flags.2?true | flags.2 | — |  |
| required | flags.4?true | flags.4 | — |  |
| restricted | flags.5?true | flags.5 | — |  |
| until_date | flags.3?int | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bound | 0 | Controlled by `flags`; present when this bit is set. |
| primary | 1 | Controlled by `flags`; present when this bit is set. |
| weak | 2 | Controlled by `flags`; present when this bit is set. |
| required | 4 | Controlled by `flags`; present when this bit is set. |
| restricted | 5 | Controlled by `flags`; present when this bit is set. |
| until_date | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountSimBindState
```

Public access: `miniproto.raw.types.AccountSimBindState`.

## Result family

[`account.SimBindState`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-sim-bind-state.md)

## Relationships

- Result family: [`account.SimBindState`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-sim-bind-state.md)
- Accepted by: [`updateSimBindState`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-sim-bind-state.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

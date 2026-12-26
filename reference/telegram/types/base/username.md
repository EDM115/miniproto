# username

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/username/

## Signature

```tl
username#b4073647 flags:# editable:flags.0?true active:flags.1?true deletable:flags.2?true expired:flags.3?true username:string = Username;
```

## Result type

`Username`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| editable | flags.0?true | flags.0 | — |  |
| active | flags.1?true | flags.1 | — |  |
| deletable | flags.2?true | flags.2 | — |  |
| expired | flags.3?true | flags.3 | — |  |
| username | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| editable | 0 | Controlled by `flags`; present when this bit is set. |
| active | 1 | Controlled by `flags`; present when this bit is set. |
| deletable | 2 | Controlled by `flags`; present when this bit is set. |
| expired | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Username
```

Public access: `miniproto.raw.types.Username`.

## Result family

[`Username`](https://edm115.github.io/miniproto/reference/telegram/types/results/username.md)

## Relationships

- Result family: [`Username`](https://edm115.github.io/miniproto/reference/telegram/types/results/username.md)
- Accepted by: [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`updateUserName`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-user-name.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# account.contentSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/content-settings/

## Signature

```tl
account.contentSettings#57e28221 flags:# sensitive_enabled:flags.0?true sensitive_can_change:flags.1?true = account.ContentSettings;
```

## Result type

`account.ContentSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sensitive_enabled | flags.0?true | flags.0 | — |  |
| sensitive_can_change | flags.1?true | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sensitive_enabled | 0 | Controlled by `flags`; present when this bit is set. |
| sensitive_can_change | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountContentSettings
```

Public access: `miniproto.raw.types.AccountContentSettings`.

## Result family

[`account.ContentSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-content-settings.md)

## Relationships

- Result family: [`account.ContentSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-content-settings.md)
- Returned by: [`account.getContentSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-content-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

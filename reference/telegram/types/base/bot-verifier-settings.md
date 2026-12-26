# botVerifierSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-verifier-settings/

## Signature

```tl
botVerifierSettings#a12aefff flags:# can_modify_custom_description:flags.1?true icon:long company:string custom_description:flags.0?TextWithEntities = BotVerifierSettings;
```

## Result type

`BotVerifierSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_modify_custom_description | flags.1?true | flags.1 | — |  |
| icon | long | — | — |  |
| company | string | — | — |  |
| custom_description | flags.0?TextWithEntities | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_modify_custom_description | 1 | Controlled by `flags`; present when this bit is set. |
| custom_description | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotVerifierSettings
```

Public access: `miniproto.raw.types.BotVerifierSettings`.

## Result family

[`BotVerifierSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-verifier-settings.md)

## Relationships

- Result family: [`BotVerifierSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-verifier-settings.md)
- Accepted by: [`botInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

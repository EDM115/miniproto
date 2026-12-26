# disallowedGiftsSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/disallowed-gifts-settings/

## Signature

```tl
disallowedGiftsSettings#71f276c4 flags:# disallow_unlimited_stargifts:flags.0?true disallow_limited_stargifts:flags.1?true disallow_unique_stargifts:flags.2?true disallow_premium_gifts:flags.3?true disallow_stargifts_from_channels:flags.4?true = DisallowedGiftsSettings;
```

## Result type

`DisallowedGiftsSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| disallow_unlimited_stargifts | flags.0?true | flags.0 | — |  |
| disallow_limited_stargifts | flags.1?true | flags.1 | — |  |
| disallow_unique_stargifts | flags.2?true | flags.2 | — |  |
| disallow_premium_gifts | flags.3?true | flags.3 | — |  |
| disallow_stargifts_from_channels | flags.4?true | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| disallow_unlimited_stargifts | 0 | Controlled by `flags`; present when this bit is set. |
| disallow_limited_stargifts | 1 | Controlled by `flags`; present when this bit is set. |
| disallow_unique_stargifts | 2 | Controlled by `flags`; present when this bit is set. |
| disallow_premium_gifts | 3 | Controlled by `flags`; present when this bit is set. |
| disallow_stargifts_from_channels | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DisallowedGiftsSettings
```

Public access: `miniproto.raw.types.DisallowedGiftsSettings`.

## Result family

[`DisallowedGiftsSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/disallowed-gifts-settings.md)

## Relationships

- Result family: [`DisallowedGiftsSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/disallowed-gifts-settings.md)
- Accepted by: [`globalPrivacySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/global-privacy-settings.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

---
title: "disallowedGiftsSettings"
description: "Telegram type disallowedGiftsSettings returning DisallowedGiftsSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "disallowedGiftsSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x71f276c4"
---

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

[`DisallowedGiftsSettings`](/reference/telegram/types/results/disallowed-gifts-settings/)

## Relationships

- Result family: [`DisallowedGiftsSettings`](/reference/telegram/types/results/disallowed-gifts-settings/)
- Accepted by: [`globalPrivacySettings`](/reference/telegram/types/base/global-privacy-settings/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)

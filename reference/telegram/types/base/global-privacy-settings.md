# globalPrivacySettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/global-privacy-settings/

## Signature

```tl
globalPrivacySettings#fe41b34f flags:# archive_and_mute_new_noncontact_peers:flags.0?true keep_archived_unmuted:flags.1?true keep_archived_folders:flags.2?true hide_read_marks:flags.3?true new_noncontact_peers_require_premium:flags.4?true display_gifts_button:flags.7?true noncontact_peers_paid_stars:flags.5?long disallowed_gifts:flags.6?DisallowedGiftsSettings = GlobalPrivacySettings;
```

## Result type

`GlobalPrivacySettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| archive_and_mute_new_noncontact_peers | flags.0?true | flags.0 | — |  |
| keep_archived_unmuted | flags.1?true | flags.1 | — |  |
| keep_archived_folders | flags.2?true | flags.2 | — |  |
| hide_read_marks | flags.3?true | flags.3 | — |  |
| new_noncontact_peers_require_premium | flags.4?true | flags.4 | — |  |
| display_gifts_button | flags.7?true | flags.7 | — |  |
| noncontact_peers_paid_stars | flags.5?long | flags.5 | — |  |
| disallowed_gifts | flags.6?DisallowedGiftsSettings | flags.6 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| archive_and_mute_new_noncontact_peers | 0 | Controlled by `flags`; present when this bit is set. |
| keep_archived_unmuted | 1 | Controlled by `flags`; present when this bit is set. |
| keep_archived_folders | 2 | Controlled by `flags`; present when this bit is set. |
| hide_read_marks | 3 | Controlled by `flags`; present when this bit is set. |
| new_noncontact_peers_require_premium | 4 | Controlled by `flags`; present when this bit is set. |
| display_gifts_button | 7 | Controlled by `flags`; present when this bit is set. |
| noncontact_peers_paid_stars | 5 | Controlled by `flags`; present when this bit is set. |
| disallowed_gifts | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GlobalPrivacySettings
```

Public access: `miniproto.raw.types.GlobalPrivacySettings`.

## Result family

[`GlobalPrivacySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/global-privacy-settings.md)

## Relationships

- Result family: [`GlobalPrivacySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/global-privacy-settings.md)
- Accepted by: [`account.setGlobalPrivacySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-global-privacy-settings.md)
- Returned by: [`account.getGlobalPrivacySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-global-privacy-settings.md), [`account.setGlobalPrivacySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-global-privacy-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

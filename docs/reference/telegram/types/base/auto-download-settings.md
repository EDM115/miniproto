---
title: "autoDownloadSettings"
description: "Telegram type autoDownloadSettings returning AutoDownloadSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "autoDownloadSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbaa57628"
---

## Signature

```tl
autoDownloadSettings#baa57628 flags:# disabled:flags.0?true video_preload_large:flags.1?true audio_preload_next:flags.2?true phonecalls_less_data:flags.3?true stories_preload:flags.4?true photo_size_max:int video_size_max:long file_size_max:long video_upload_maxbitrate:int small_queue_active_operations_max:int large_queue_active_operations_max:int = AutoDownloadSettings;
```

## Result type

`AutoDownloadSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| disabled | flags.0?true | flags.0 | — |  |
| video_preload_large | flags.1?true | flags.1 | — |  |
| audio_preload_next | flags.2?true | flags.2 | — |  |
| phonecalls_less_data | flags.3?true | flags.3 | — |  |
| stories_preload | flags.4?true | flags.4 | — |  |
| photo_size_max | int | — | — |  |
| video_size_max | long | — | — |  |
| file_size_max | long | — | — |  |
| video_upload_maxbitrate | int | — | — |  |
| small_queue_active_operations_max | int | — | — |  |
| large_queue_active_operations_max | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| disabled | 0 | Controlled by `flags`; present when this bit is set. |
| video_preload_large | 1 | Controlled by `flags`; present when this bit is set. |
| audio_preload_next | 2 | Controlled by `flags`; present when this bit is set. |
| phonecalls_less_data | 3 | Controlled by `flags`; present when this bit is set. |
| stories_preload | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AutoDownloadSettings
```

Public access: `miniproto.raw.types.AutoDownloadSettings`.

## Result family

[`AutoDownloadSettings`](/reference/telegram/types/results/auto-download-settings/)

## Relationships

- Result family: [`AutoDownloadSettings`](/reference/telegram/types/results/auto-download-settings/)
- Accepted by: [`account.saveAutoDownloadSettings()`](/reference/telegram/functions/account/save-auto-download-settings/), [`account.autoDownloadSettings`](/reference/telegram/types/account/auto-download-settings/)

[Schema sources](/reference/telegram/#provenance)

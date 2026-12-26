---
title: "wallPaperSettings"
description: "Telegram type wallPaperSettings returning WallPaperSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallPaperSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x372efcd0"
---

## Signature

```tl
wallPaperSettings#372efcd0 flags:# blur:flags.1?true motion:flags.2?true background_color:flags.0?int second_background_color:flags.4?int third_background_color:flags.5?int fourth_background_color:flags.6?int intensity:flags.3?int rotation:flags.4?int emoticon:flags.7?string = WallPaperSettings;
```

## Result type

`WallPaperSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| blur | flags.1?true | flags.1 | — |  |
| motion | flags.2?true | flags.2 | — |  |
| background_color | flags.0?int | flags.0 | — |  |
| second_background_color | flags.4?int | flags.4 | — |  |
| third_background_color | flags.5?int | flags.5 | — |  |
| fourth_background_color | flags.6?int | flags.6 | — |  |
| intensity | flags.3?int | flags.3 | — |  |
| rotation | flags.4?int | flags.4 | — |  |
| emoticon | flags.7?string | flags.7 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| blur | 1 | Controlled by `flags`; present when this bit is set. |
| motion | 2 | Controlled by `flags`; present when this bit is set. |
| background_color | 0 | Controlled by `flags`; present when this bit is set. |
| second_background_color | 4 | Controlled by `flags`; present when this bit is set. |
| third_background_color | 5 | Controlled by `flags`; present when this bit is set. |
| fourth_background_color | 6 | Controlled by `flags`; present when this bit is set. |
| intensity | 3 | Controlled by `flags`; present when this bit is set. |
| rotation | 4 | Controlled by `flags`; present when this bit is set. |
| emoticon | 7 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WallPaperSettings
```

Public access: `miniproto.raw.types.WallPaperSettings`.

## Result family

[`WallPaperSettings`](/reference/telegram/types/results/wall-paper-settings/)

## Relationships

- Result family: [`WallPaperSettings`](/reference/telegram/types/results/wall-paper-settings/)
- Accepted by: [`account.installWallPaper()`](/reference/telegram/functions/account/install-wall-paper/), [`account.saveWallPaper()`](/reference/telegram/functions/account/save-wall-paper/), [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/), [`messages.setChatWallPaper()`](/reference/telegram/functions/messages/set-chat-wall-paper/), [`inputThemeSettings`](/reference/telegram/types/base/input-theme-settings/), [`wallPaper`](/reference/telegram/types/base/wall-paper/), [`wallPaperNoFile`](/reference/telegram/types/base/wall-paper-no-file/)

[Schema sources](/reference/telegram/#provenance)

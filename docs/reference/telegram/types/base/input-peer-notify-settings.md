---
title: "inputPeerNotifySettings"
description: "Telegram type inputPeerNotifySettings returning InputPeerNotifySettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPeerNotifySettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcacb6ae2"
---

## Signature

```tl
inputPeerNotifySettings#cacb6ae2 flags:# show_previews:flags.0?Bool silent:flags.1?Bool mute_until:flags.2?int sound:flags.3?NotificationSound stories_muted:flags.6?Bool stories_hide_sender:flags.7?Bool stories_sound:flags.8?NotificationSound = InputPeerNotifySettings;
```

## Result type

`InputPeerNotifySettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| show_previews | flags.0?Bool | flags.0 | — |  |
| silent | flags.1?Bool | flags.1 | — |  |
| mute_until | flags.2?int | flags.2 | — |  |
| sound | flags.3?NotificationSound | flags.3 | — |  |
| stories_muted | flags.6?Bool | flags.6 | — |  |
| stories_hide_sender | flags.7?Bool | flags.7 | — |  |
| stories_sound | flags.8?NotificationSound | flags.8 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| show_previews | 0 | Controlled by `flags`; present when this bit is set. |
| silent | 1 | Controlled by `flags`; present when this bit is set. |
| mute_until | 2 | Controlled by `flags`; present when this bit is set. |
| sound | 3 | Controlled by `flags`; present when this bit is set. |
| stories_muted | 6 | Controlled by `flags`; present when this bit is set. |
| stories_hide_sender | 7 | Controlled by `flags`; present when this bit is set. |
| stories_sound | 8 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputPeerNotifySettings
```

Public access: `miniproto.raw.types.InputPeerNotifySettings`.

## Result family

[`InputPeerNotifySettings`](/reference/telegram/types/results/input-peer-notify-settings/)

## Relationships

- Result family: [`InputPeerNotifySettings`](/reference/telegram/types/results/input-peer-notify-settings/)
- Accepted by: [`account.updateNotifySettings()`](/reference/telegram/functions/account/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)

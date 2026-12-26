---
title: "profileTabVoice"
description: "Telegram type profileTabVoice returning ProfileTab."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "profileTabVoice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe477092e"
---

## Signature

```tl
profileTabVoice#e477092e = ProfileTab;
```

## Result type

`ProfileTab`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import ProfileTabVoice
```

Public access: `miniproto.raw.types.ProfileTabVoice`.

## Result family

[`ProfileTab`](/reference/telegram/types/results/profile-tab/)

## Relationships

- Result family: [`ProfileTab`](/reference/telegram/types/results/profile-tab/)
- Related constructors: [`profileTabFiles`](/reference/telegram/types/base/profile-tab-files/), [`profileTabGifs`](/reference/telegram/types/base/profile-tab-gifs/), [`profileTabGifts`](/reference/telegram/types/base/profile-tab-gifts/), [`profileTabLinks`](/reference/telegram/types/base/profile-tab-links/), [`profileTabMedia`](/reference/telegram/types/base/profile-tab-media/), [`profileTabMusic`](/reference/telegram/types/base/profile-tab-music/), [`profileTabPosts`](/reference/telegram/types/base/profile-tab-posts/)
- Accepted by: [`account.setMainProfileTab()`](/reference/telegram/functions/account/set-main-profile-tab/), [`channels.setMainProfileTab()`](/reference/telegram/functions/channels/set-main-profile-tab/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)

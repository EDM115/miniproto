---
title: "help.deepLinkInfo"
description: "Telegram type help.deepLinkInfo returning help.DeepLinkInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.deepLinkInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6a4ee832"
---

## Signature

```tl
help.deepLinkInfo#6a4ee832 flags:# update_app:flags.0?true message:string entities:flags.1?Vector<MessageEntity> = help.DeepLinkInfo;
```

## Result type

`help.DeepLinkInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| update_app | flags.0?true | flags.0 | — |  |
| message | string | — | — |  |
| entities | flags.1?Vector<MessageEntity> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| update_app | 0 | Controlled by `flags`; present when this bit is set. |
| entities | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpDeepLinkInfo
```

Public access: `miniproto.raw.types.HelpDeepLinkInfo`.

## Result family

[`help.DeepLinkInfo`](/reference/telegram/types/results/help-deep-link-info/)

## Relationships

- Result family: [`help.DeepLinkInfo`](/reference/telegram/types/results/help-deep-link-info/)
- Related constructors: [`help.deepLinkInfoEmpty`](/reference/telegram/types/help/deep-link-info-empty/)
- Returned by: [`help.getDeepLinkInfo()`](/reference/telegram/functions/help/get-deep-link-info/)

[Schema sources](/reference/telegram/#provenance)

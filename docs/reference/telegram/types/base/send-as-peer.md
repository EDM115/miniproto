---
title: "sendAsPeer"
description: "Telegram type sendAsPeer returning SendAsPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "sendAsPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb81c7034"
---

## Signature

```tl
sendAsPeer#b81c7034 flags:# premium_required:flags.0?true peer:Peer = SendAsPeer;
```

## Result type

`SendAsPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| premium_required | flags.0?true | flags.0 | — |  |
| peer | Peer | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| premium_required | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SendAsPeer
```

Public access: `miniproto.raw.types.SendAsPeer`.

## Result family

[`SendAsPeer`](/reference/telegram/types/results/send-as-peer/)

## Relationships

- Result family: [`SendAsPeer`](/reference/telegram/types/results/send-as-peer/)
- Accepted by: [`channels.sendAsPeers`](/reference/telegram/types/channels/send-as-peers/)

[Schema sources](/reference/telegram/#provenance)

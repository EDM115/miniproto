---
title: "help.peerColors"
description: "Telegram type help.peerColors returning help.PeerColors."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.peerColors"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x00f8ed08"
---

## Signature

```tl
help.peerColors#00f8ed08 hash:int colors:Vector<help.PeerColorOption> = help.PeerColors;
```

## Result type

`help.PeerColors`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| colors | Vector<help.PeerColorOption> | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpPeerColors
```

Public access: `miniproto.raw.types.HelpPeerColors`.

## Result family

[`help.PeerColors`](/reference/telegram/types/results/help-peer-colors/)

## Relationships

- Result family: [`help.PeerColors`](/reference/telegram/types/results/help-peer-colors/)
- Related constructors: [`help.peerColorsNotModified`](/reference/telegram/types/help/peer-colors-not-modified/)
- Returned by: [`help.getPeerColors()`](/reference/telegram/functions/help/get-peer-colors/), [`help.getPeerProfileColors()`](/reference/telegram/functions/help/get-peer-profile-colors/)

[Schema sources](/reference/telegram/#provenance)

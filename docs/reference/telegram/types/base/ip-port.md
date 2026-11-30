---
title: "ipPort"
description: "Telegram type ipPort returning IpPort."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "ipPort"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd433ad73"
---

## Signature

```tl
ipPort#d433ad73 ipv4:int port:int = IpPort;
```

## Result type

`IpPort`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| ipv4 | int | — | — |  |
| port | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import IpPort
```

Public access: `miniproto.raw.types.IpPort`.

## Result family

[`IpPort`](/reference/telegram/types/results/ip-port/)

## Relationships

- Result family: [`IpPort`](/reference/telegram/types/results/ip-port/)
- Related constructors: [`ipPortSecret`](/reference/telegram/types/base/ip-port-secret/)
- Accepted by: [`accessPointRule`](/reference/telegram/types/base/access-point-rule/)

[Schema sources](/reference/telegram/#provenance)

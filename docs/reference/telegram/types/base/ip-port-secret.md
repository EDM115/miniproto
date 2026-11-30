---
title: "ipPortSecret"
description: "Telegram type ipPortSecret returning IpPort."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "ipPortSecret"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x37982646"
---

## Signature

```tl
ipPortSecret#37982646 ipv4:int port:int secret:bytes = IpPort;
```

## Result type

`IpPort`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| ipv4 | int | — | — |  |
| port | int | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import IpPortSecret
```

Public access: `miniproto.raw.types.IpPortSecret`.

## Result family

[`IpPort`](/reference/telegram/types/results/ip-port/)

## Relationships

- Result family: [`IpPort`](/reference/telegram/types/results/ip-port/)
- Related constructors: [`ipPort`](/reference/telegram/types/base/ip-port/)
- Accepted by: [`accessPointRule`](/reference/telegram/types/base/access-point-rule/)

[Schema sources](/reference/telegram/#provenance)

---
title: "accessPointRule"
description: "Telegram type accessPointRule returning AccessPointRule."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "accessPointRule"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x4679b65f"
---

## Signature

```tl
accessPointRule#4679b65f phone_prefix_rules:string dc_id:int ips:vector<IpPort> = AccessPointRule;
```

## Result type

`AccessPointRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_prefix_rules | string | — | — |  |
| dc_id | int | — | — |  |
| ips | vector<IpPort> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccessPointRule
```

Public access: `miniproto.raw.types.AccessPointRule`.

## Result family

[`AccessPointRule`](/reference/telegram/types/results/access-point-rule/)

## Relationships

- Result family: [`AccessPointRule`](/reference/telegram/types/results/access-point-rule/)
- Accepted by: [`help.configSimple`](/reference/telegram/types/help/config-simple/)

[Schema sources](/reference/telegram/#provenance)

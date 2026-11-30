---
title: "dcOption"
description: "Telegram type dcOption returning DcOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "dcOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x18b7a10d"
---

## Signature

```tl
dcOption#18b7a10d flags:# ipv6:flags.0?true media_only:flags.1?true tcpo_only:flags.2?true cdn:flags.3?true static:flags.4?true this_port_only:flags.5?true id:int ip_address:string port:int secret:flags.10?bytes = DcOption;
```

## Result type

`DcOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| ipv6 | flags.0?true | flags.0 | — |  |
| media_only | flags.1?true | flags.1 | — |  |
| tcpo_only | flags.2?true | flags.2 | — |  |
| cdn | flags.3?true | flags.3 | — |  |
| static | flags.4?true | flags.4 | — |  |
| this_port_only | flags.5?true | flags.5 | — |  |
| id | int | — | — |  |
| ip_address | string | — | — |  |
| port | int | — | — |  |
| secret | flags.10?bytes | flags.10 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| ipv6 | 0 | Controlled by `flags`; present when this bit is set. |
| media_only | 1 | Controlled by `flags`; present when this bit is set. |
| tcpo_only | 2 | Controlled by `flags`; present when this bit is set. |
| cdn | 3 | Controlled by `flags`; present when this bit is set. |
| static | 4 | Controlled by `flags`; present when this bit is set. |
| this_port_only | 5 | Controlled by `flags`; present when this bit is set. |
| secret | 10 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DcOption
```

Public access: `miniproto.raw.types.DcOption`.

## Result family

[`DcOption`](/reference/telegram/types/results/dc-option/)

## Relationships

- Result family: [`DcOption`](/reference/telegram/types/results/dc-option/)
- Accepted by: [`config`](/reference/telegram/types/base/config/), [`updateDcOptions`](/reference/telegram/types/base/update-dc-options/)

[Schema sources](/reference/telegram/#provenance)

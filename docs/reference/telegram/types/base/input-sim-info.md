---
title: "inputSimInfo"
description: "Telegram type inputSimInfo returning InputSimInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputSimInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xaa73cfff"
---

## Signature

```tl
inputSimInfo#aa73cfff flags:# ambiguous:flags.1?true subscription_id:flags.0?int carrier:flags.2?string ios_token:flags.3?string = InputSimInfo;
```

## Result type

`InputSimInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| ambiguous | flags.1?true | flags.1 | — |  |
| subscription_id | flags.0?int | flags.0 | — |  |
| carrier | flags.2?string | flags.2 | — |  |
| ios_token | flags.3?string | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| ambiguous | 1 | Controlled by `flags`; present when this bit is set. |
| subscription_id | 0 | Controlled by `flags`; present when this bit is set. |
| carrier | 2 | Controlled by `flags`; present when this bit is set. |
| ios_token | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputSimInfo
```

Public access: `miniproto.raw.types.InputSimInfo`.

## Result family

[`InputSimInfo`](/reference/telegram/types/results/input-sim-info/)

## Relationships

- Result family: [`InputSimInfo`](/reference/telegram/types/results/input-sim-info/)
- Accepted by: [`inputSimBindDiagnosticEvent`](/reference/telegram/types/base/input-sim-bind-diagnostic-event/)

[Schema sources](/reference/telegram/#provenance)

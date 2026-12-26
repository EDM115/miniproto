---
title: "inputClientProxy"
description: "Telegram type inputClientProxy returning InputClientProxy."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputClientProxy"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x75588b3f"
---

## Signature

```tl
inputClientProxy#75588b3f address:string port:int = InputClientProxy;
```

## Result type

`InputClientProxy`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| address | string | — | — |  |
| port | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputClientProxy
```

Public access: `miniproto.raw.types.InputClientProxy`.

## Result family

[`InputClientProxy`](/reference/telegram/types/results/input-client-proxy/)

## Relationships

- Result family: [`InputClientProxy`](/reference/telegram/types/results/input-client-proxy/)
- Accepted by: [`initConnection()`](/reference/telegram/functions/base/init-connection/)

[Schema sources](/reference/telegram/#provenance)

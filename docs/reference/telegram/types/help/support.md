---
title: "help.support"
description: "Telegram type help.support returning help.Support."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.support"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x17c6b5f6"
---

## Signature

```tl
help.support#17c6b5f6 phone_number:string user:User = help.Support;
```

## Result type

`help.Support`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_number | string | — | — |  |
| user | User | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpSupport
```

Public access: `miniproto.raw.types.HelpSupport`.

## Result family

[`help.Support`](/reference/telegram/types/results/help-support/)

## Relationships

- Result family: [`help.Support`](/reference/telegram/types/results/help-support/)
- Returned by: [`help.getSupport()`](/reference/telegram/functions/help/get-support/)

[Schema sources](/reference/telegram/#provenance)

---
title: "businessGreetingMessage"
description: "Telegram type businessGreetingMessage returning BusinessGreetingMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessGreetingMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe519abab"
---

## Signature

```tl
businessGreetingMessage#e519abab shortcut_id:int recipients:BusinessRecipients no_activity_days:int = BusinessGreetingMessage;
```

## Result type

`BusinessGreetingMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — |  |
| recipients | BusinessRecipients | — | — |  |
| no_activity_days | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import BusinessGreetingMessage
```

Public access: `miniproto.raw.types.BusinessGreetingMessage`.

## Result family

[`BusinessGreetingMessage`](/reference/telegram/types/results/business-greeting-message/)

## Relationships

- Result family: [`BusinessGreetingMessage`](/reference/telegram/types/results/business-greeting-message/)
- Accepted by: [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)

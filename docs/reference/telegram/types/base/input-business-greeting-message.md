---
title: "inputBusinessGreetingMessage"
description: "Telegram type inputBusinessGreetingMessage returning InputBusinessGreetingMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBusinessGreetingMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0194cb3b"
---

## Signature

```tl
inputBusinessGreetingMessage#0194cb3b shortcut_id:int recipients:InputBusinessRecipients no_activity_days:int = InputBusinessGreetingMessage;
```

## Result type

`InputBusinessGreetingMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — |  |
| recipients | InputBusinessRecipients | — | — |  |
| no_activity_days | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBusinessGreetingMessage
```

Public access: `miniproto.raw.types.InputBusinessGreetingMessage`.

## Result family

[`InputBusinessGreetingMessage`](/reference/telegram/types/results/input-business-greeting-message/)

## Relationships

- Result family: [`InputBusinessGreetingMessage`](/reference/telegram/types/results/input-business-greeting-message/)
- Accepted by: [`account.updateBusinessGreetingMessage()`](/reference/telegram/functions/account/update-business-greeting-message/)

[Schema sources](/reference/telegram/#provenance)

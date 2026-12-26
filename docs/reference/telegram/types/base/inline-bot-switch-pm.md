---
title: "inlineBotSwitchPM"
description: "Telegram type inlineBotSwitchPM returning InlineBotSwitchPM."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inlineBotSwitchPM"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3c20629f"
---

## Signature

```tl
inlineBotSwitchPM#3c20629f text:string start_param:string = InlineBotSwitchPM;
```

## Result type

`InlineBotSwitchPM`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| text | string | — | — |  |
| start_param | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InlineBotSwitchPM
```

Public access: `miniproto.raw.types.InlineBotSwitchPM`.

## Result family

[`InlineBotSwitchPM`](/reference/telegram/types/results/inline-bot-switch-pm/)

## Relationships

- Result family: [`InlineBotSwitchPM`](/reference/telegram/types/results/inline-bot-switch-pm/)
- Accepted by: [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`messages.botResults`](/reference/telegram/types/messages/bot-results/)

[Schema sources](/reference/telegram/#provenance)

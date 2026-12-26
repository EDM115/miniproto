---
title: "widgetQueryTypeData"
description: "Telegram type widgetQueryTypeData returning WidgetQueryType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "widgetQueryTypeData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x16d8cf0b"
---

## Signature

```tl
widgetQueryTypeData#16d8cf0b flags:# with_wallet:flags.0?true = WidgetQueryType;
```

## Result type

`WidgetQueryType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| with_wallet | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| with_wallet | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WidgetQueryTypeData
```

Public access: `miniproto.raw.types.WidgetQueryTypeData`.

## Result family

[`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)

## Relationships

- Result family: [`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)
- Related constructors: [`widgetQueryTypeSentTransaction`](/reference/telegram/types/base/widget-query-type-sent-transaction/), [`widgetQueryTypeSignData`](/reference/telegram/types/base/widget-query-type-sign-data/)
- Accepted by: [`bots.getProfileWidgetQueryAnswer()`](/reference/telegram/functions/bots/get-profile-widget-query-answer/), [`messages.getBotWidgetQueryAnswer()`](/reference/telegram/functions/messages/get-bot-widget-query-answer/), [`updateBotProfileWidgetQuery`](/reference/telegram/types/base/update-bot-profile-widget-query/), [`updateBotWidgetCopyQuery`](/reference/telegram/types/base/update-bot-widget-copy-query/), [`updateBotWidgetQuery`](/reference/telegram/types/base/update-bot-widget-query/), [`updateInlineBotWidgetQuery`](/reference/telegram/types/base/update-inline-bot-widget-query/)

[Schema sources](/reference/telegram/#provenance)

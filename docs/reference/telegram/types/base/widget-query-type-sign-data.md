---
title: "widgetQueryTypeSignData"
description: "Telegram type widgetQueryTypeSignData returning WidgetQueryType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "widgetQueryTypeSignData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x192047dc"
---

## Signature

```tl
widgetQueryTypeSignData#192047dc wallet:UserWallet sign_data:DataJSON = WidgetQueryType;
```

## Result type

`WidgetQueryType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| wallet | UserWallet | — | — |  |
| sign_data | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import WidgetQueryTypeSignData
```

Public access: `miniproto.raw.types.WidgetQueryTypeSignData`.

## Result family

[`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)

## Relationships

- Result family: [`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)
- Related constructors: [`widgetQueryTypeData`](/reference/telegram/types/base/widget-query-type-data/), [`widgetQueryTypeSentTransaction`](/reference/telegram/types/base/widget-query-type-sent-transaction/)
- Accepted by: [`bots.getProfileWidgetQueryAnswer()`](/reference/telegram/functions/bots/get-profile-widget-query-answer/), [`messages.getBotWidgetQueryAnswer()`](/reference/telegram/functions/messages/get-bot-widget-query-answer/), [`updateBotProfileWidgetQuery`](/reference/telegram/types/base/update-bot-profile-widget-query/), [`updateBotWidgetCopyQuery`](/reference/telegram/types/base/update-bot-widget-copy-query/), [`updateBotWidgetQuery`](/reference/telegram/types/base/update-bot-widget-query/), [`updateInlineBotWidgetQuery`](/reference/telegram/types/base/update-inline-bot-widget-query/)

[Schema sources](/reference/telegram/#provenance)

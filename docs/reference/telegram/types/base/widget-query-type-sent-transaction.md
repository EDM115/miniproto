---
title: "widgetQueryTypeSentTransaction"
description: "Telegram type widgetQueryTypeSentTransaction returning WidgetQueryType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "widgetQueryTypeSentTransaction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xff3b33b4"
---

## Signature

```tl
widgetQueryTypeSentTransaction#ff3b33b4 wallet:UserWallet msg_hash:string = WidgetQueryType;
```

## Result type

`WidgetQueryType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| wallet | UserWallet | — | — |  |
| msg_hash | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import WidgetQueryTypeSentTransaction
```

Public access: `miniproto.raw.types.WidgetQueryTypeSentTransaction`.

## Result family

[`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)

## Relationships

- Result family: [`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)
- Related constructors: [`widgetQueryTypeData`](/reference/telegram/types/base/widget-query-type-data/), [`widgetQueryTypeSignData`](/reference/telegram/types/base/widget-query-type-sign-data/)
- Accepted by: [`bots.getProfileWidgetQueryAnswer()`](/reference/telegram/functions/bots/get-profile-widget-query-answer/), [`messages.getBotWidgetQueryAnswer()`](/reference/telegram/functions/messages/get-bot-widget-query-answer/), [`updateBotProfileWidgetQuery`](/reference/telegram/types/base/update-bot-profile-widget-query/), [`updateBotWidgetCopyQuery`](/reference/telegram/types/base/update-bot-widget-copy-query/), [`updateBotWidgetQuery`](/reference/telegram/types/base/update-bot-widget-query/), [`updateInlineBotWidgetQuery`](/reference/telegram/types/base/update-inline-bot-widget-query/)

[Schema sources](/reference/telegram/#provenance)

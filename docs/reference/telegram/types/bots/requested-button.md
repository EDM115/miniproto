---
title: "bots.requestedButton"
description: "Telegram type bots.requestedButton returning bots.RequestedButton."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "bots.requestedButton"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "bots"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf13bbcd7"
---

## Signature

```tl
bots.requestedButton#f13bbcd7 webapp_req_id:string = bots.RequestedButton;
```

## Result type

`bots.RequestedButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| webapp_req_id | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotsRequestedButton
```

Public access: `miniproto.raw.types.BotsRequestedButton`.

## Result family

[`bots.RequestedButton`](/reference/telegram/types/results/bots-requested-button/)

## Relationships

- Result family: [`bots.RequestedButton`](/reference/telegram/types/results/bots-requested-button/)
- Returned by: [`bots.requestWebViewButton()`](/reference/telegram/functions/bots/request-web-view-button/)

[Schema sources](/reference/telegram/#provenance)

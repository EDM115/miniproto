---
title: "inputMessageReadMetric"
description: "Telegram type inputMessageReadMetric returning InputMessageReadMetric."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputMessageReadMetric"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x402b4495"
---

## Signature

```tl
inputMessageReadMetric#402b4495 msg_id:int view_id:long time_in_view_ms:int active_time_in_view_ms:int height_to_viewport_ratio_permille:int seen_range_ratio_permille:int = InputMessageReadMetric;
```

## Result type

`InputMessageReadMetric`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| msg_id | int | — | — |  |
| view_id | long | — | — |  |
| time_in_view_ms | int | — | — |  |
| active_time_in_view_ms | int | — | — |  |
| height_to_viewport_ratio_permille | int | — | — |  |
| seen_range_ratio_permille | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputMessageReadMetric
```

Public access: `miniproto.raw.types.InputMessageReadMetric`.

## Result family

[`InputMessageReadMetric`](/reference/telegram/types/results/input-message-read-metric/)

## Relationships

- Result family: [`InputMessageReadMetric`](/reference/telegram/types/results/input-message-read-metric/)
- Accepted by: [`messages.reportReadMetrics`](/reference/telegram/functions/messages/report-read-metrics/)

[Schema sources](/reference/telegram/#provenance)

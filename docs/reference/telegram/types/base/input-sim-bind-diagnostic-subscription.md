---
title: "inputSimBindDiagnosticSubscription"
description: "Telegram type inputSimBindDiagnosticSubscription returning InputSimBindDiagnosticSubscription."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputSimBindDiagnosticSubscription"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x24ece61c"
---

## Signature

```tl
inputSimBindDiagnosticSubscription#24ece61c flags:# subscription_id:int slot_index:flags.0?int sim_state:flags.1?int home_mcc_mnc:flags.2?string = InputSimBindDiagnosticSubscription;
```

## Result type

`InputSimBindDiagnosticSubscription`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| subscription_id | int | — | — |  |
| slot_index | flags.0?int | flags.0 | — |  |
| sim_state | flags.1?int | flags.1 | — |  |
| home_mcc_mnc | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| slot_index | 0 | Controlled by `flags`; present when this bit is set. |
| sim_state | 1 | Controlled by `flags`; present when this bit is set. |
| home_mcc_mnc | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputSimBindDiagnosticSubscription
```

Public access: `miniproto.raw.types.InputSimBindDiagnosticSubscription`.

## Result family

[`InputSimBindDiagnosticSubscription`](/reference/telegram/types/results/input-sim-bind-diagnostic-subscription/)

## Relationships

- Result family: [`InputSimBindDiagnosticSubscription`](/reference/telegram/types/results/input-sim-bind-diagnostic-subscription/)
- Accepted by: [`inputSimBindDiagnosticEvent`](/reference/telegram/types/base/input-sim-bind-diagnostic-event/)

[Schema sources](/reference/telegram/#provenance)

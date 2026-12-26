# inputSimBindDiagnosticSubscription

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-sim-bind-diagnostic-subscription/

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

[`InputSimBindDiagnosticSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sim-bind-diagnostic-subscription.md)

## Relationships

- Result family: [`InputSimBindDiagnosticSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sim-bind-diagnostic-subscription.md)
- Accepted by: [`inputSimBindDiagnosticEvent`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sim-bind-diagnostic-event.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

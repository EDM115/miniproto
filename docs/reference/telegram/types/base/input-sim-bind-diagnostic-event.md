---
title: "inputSimBindDiagnosticEvent"
description: "Telegram type inputSimBindDiagnosticEvent returning InputSimBindDiagnosticEvent."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputSimBindDiagnosticEvent"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xca57b6f6"
---

## Signature

```tl
inputSimBindDiagnosticEvent#ca57b6f6 flags:# sim_present:flags.11?true sim_changed:flags.12?true event_id:string correlation_id:flags.14?string trigger:string network:string client_date:int subscriptions:flags.0?Vector<InputSimBindDiagnosticSubscription> active_subscription_count:flags.1?int background_seconds:flags.2?int check_duration_ms:flags.3?int reason:flags.4?string ui_event:flags.5?string local_bound_subscription_id:flags.6?int code_entry:flags.7?string retriever_result:flags.8?string retriever_error:flags.15?string cached_state_age_seconds:flags.9?int last_server_outcome:flags.10?string sim:flags.13?InputSimInfo = InputSimBindDiagnosticEvent;
```

## Result type

`InputSimBindDiagnosticEvent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sim_present | flags.11?true | flags.11 | — |  |
| sim_changed | flags.12?true | flags.12 | — |  |
| event_id | string | — | — |  |
| correlation_id | flags.14?string | flags.14 | — |  |
| trigger | string | — | — |  |
| network | string | — | — |  |
| client_date | int | — | — |  |
| subscriptions | flags.0?Vector<InputSimBindDiagnosticSubscription> | flags.0 | — |  |
| active_subscription_count | flags.1?int | flags.1 | — |  |
| background_seconds | flags.2?int | flags.2 | — |  |
| check_duration_ms | flags.3?int | flags.3 | — |  |
| reason | flags.4?string | flags.4 | — |  |
| ui_event | flags.5?string | flags.5 | — |  |
| local_bound_subscription_id | flags.6?int | flags.6 | — |  |
| code_entry | flags.7?string | flags.7 | — |  |
| retriever_result | flags.8?string | flags.8 | — |  |
| retriever_error | flags.15?string | flags.15 | — |  |
| cached_state_age_seconds | flags.9?int | flags.9 | — |  |
| last_server_outcome | flags.10?string | flags.10 | — |  |
| sim | flags.13?InputSimInfo | flags.13 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sim_present | 11 | Controlled by `flags`; present when this bit is set. |
| sim_changed | 12 | Controlled by `flags`; present when this bit is set. |
| correlation_id | 14 | Controlled by `flags`; present when this bit is set. |
| subscriptions | 0 | Controlled by `flags`; present when this bit is set. |
| active_subscription_count | 1 | Controlled by `flags`; present when this bit is set. |
| background_seconds | 2 | Controlled by `flags`; present when this bit is set. |
| check_duration_ms | 3 | Controlled by `flags`; present when this bit is set. |
| reason | 4 | Controlled by `flags`; present when this bit is set. |
| ui_event | 5 | Controlled by `flags`; present when this bit is set. |
| local_bound_subscription_id | 6 | Controlled by `flags`; present when this bit is set. |
| code_entry | 7 | Controlled by `flags`; present when this bit is set. |
| retriever_result | 8 | Controlled by `flags`; present when this bit is set. |
| retriever_error | 15 | Controlled by `flags`; present when this bit is set. |
| cached_state_age_seconds | 9 | Controlled by `flags`; present when this bit is set. |
| last_server_outcome | 10 | Controlled by `flags`; present when this bit is set. |
| sim | 13 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputSimBindDiagnosticEvent
```

Public access: `miniproto.raw.types.InputSimBindDiagnosticEvent`.

## Result family

[`InputSimBindDiagnosticEvent`](/reference/telegram/types/results/input-sim-bind-diagnostic-event/)

## Relationships

- Result family: [`InputSimBindDiagnosticEvent`](/reference/telegram/types/results/input-sim-bind-diagnostic-event/)
- Accepted by: [`account.reportSimBindDiagnostics()`](/reference/telegram/functions/account/report-sim-bind-diagnostics/)

[Schema sources](/reference/telegram/#provenance)

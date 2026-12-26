---
title: "smsjobs.eligibleToJoin"
description: "Telegram type smsjobs.eligibleToJoin returning smsjobs.EligibilityToJoin."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "smsjobs.eligibleToJoin"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "smsjobs"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdc8b44cf"
---

## Signature

```tl
smsjobs.eligibleToJoin#dc8b44cf terms_url:string monthly_sent_sms:int = smsjobs.EligibilityToJoin;
```

## Result type

`smsjobs.EligibilityToJoin`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| terms_url | string | — | — |  |
| monthly_sent_sms | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import SmsjobsEligibleToJoin
```

Public access: `miniproto.raw.types.SmsjobsEligibleToJoin`.

## Result family

[`smsjobs.EligibilityToJoin`](/reference/telegram/types/results/smsjobs-eligibility-to-join/)

## Relationships

- Result family: [`smsjobs.EligibilityToJoin`](/reference/telegram/types/results/smsjobs-eligibility-to-join/)
- Returned by: [`smsjobs.isEligibleToJoin()`](/reference/telegram/functions/smsjobs/is-eligible-to-join/)

[Schema sources](/reference/telegram/#provenance)

# smsjobs.eligibleToJoin

Source: https://edm115.github.io/miniproto/reference/telegram/types/smsjobs/eligible-to-join/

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

[`smsjobs.EligibilityToJoin`](https://edm115.github.io/miniproto/reference/telegram/types/results/smsjobs-eligibility-to-join.md)

## Relationships

- Result family: [`smsjobs.EligibilityToJoin`](https://edm115.github.io/miniproto/reference/telegram/types/results/smsjobs-eligibility-to-join.md)
- Returned by: [`smsjobs.isEligibleToJoin()`](https://edm115.github.io/miniproto/reference/telegram/functions/smsjobs/is-eligible-to-join.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# requirementToContactPaidMessages

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/requirement-to-contact-paid-messages/

## Signature

```tl
requirementToContactPaidMessages#b4f67e93 stars_amount:long = RequirementToContact;
```

## Result type

`RequirementToContact`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stars_amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import RequirementToContactPaidMessages
```

Public access: `miniproto.raw.types.RequirementToContactPaidMessages`.

## Result family

[`RequirementToContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/requirement-to-contact.md)

## Relationships

- Result family: [`RequirementToContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/requirement-to-contact.md)
- Related constructors: [`requirementToContactEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/requirement-to-contact-empty.md), [`requirementToContactPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/requirement-to-contact-premium.md)
- Returned by: [`users.getRequirementsToContact()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-requirements-to-contact.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

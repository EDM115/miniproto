---
title: "requirementToContactPaidMessages"
description: "Telegram type requirementToContactPaidMessages returning RequirementToContact."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "requirementToContactPaidMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb4f67e93"
---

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

[`RequirementToContact`](/reference/telegram/types/results/requirement-to-contact/)

## Relationships

- Result family: [`RequirementToContact`](/reference/telegram/types/results/requirement-to-contact/)
- Related constructors: [`requirementToContactEmpty`](/reference/telegram/types/base/requirement-to-contact-empty/), [`requirementToContactPremium`](/reference/telegram/types/base/requirement-to-contact-premium/)
- Returned by: [`users.getRequirementsToContact()`](/reference/telegram/functions/users/get-requirements-to-contact/)

[Schema sources](/reference/telegram/#provenance)

---
title: "help.termsOfServiceUpdate"
description: "Telegram type help.termsOfServiceUpdate returning help.TermsOfServiceUpdate."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.termsOfServiceUpdate"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x28ecf961"
---

## Signature

```tl
help.termsOfServiceUpdate#28ecf961 expires:int terms_of_service:help.TermsOfService = help.TermsOfServiceUpdate;
```

## Result type

`help.TermsOfServiceUpdate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| expires | int | — | — |  |
| terms_of_service | help.TermsOfService | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpTermsOfServiceUpdate
```

Public access: `miniproto.raw.types.HelpTermsOfServiceUpdate`.

## Result family

[`help.TermsOfServiceUpdate`](/reference/telegram/types/results/help-terms-of-service-update/)

## Relationships

- Result family: [`help.TermsOfServiceUpdate`](/reference/telegram/types/results/help-terms-of-service-update/)
- Related constructors: [`help.termsOfServiceUpdateEmpty`](/reference/telegram/types/help/terms-of-service-update-empty/)
- Returned by: [`help.getTermsOfServiceUpdate()`](/reference/telegram/functions/help/get-terms-of-service-update/)

[Schema sources](/reference/telegram/#provenance)

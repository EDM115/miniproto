---
title: "help.termsOfServiceUpdateEmpty"
description: "Telegram type help.termsOfServiceUpdateEmpty returning help.TermsOfServiceUpdate."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.termsOfServiceUpdateEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe3309f7f"
---

## Signature

```tl
help.termsOfServiceUpdateEmpty#e3309f7f expires:int = help.TermsOfServiceUpdate;
```

## Result type

`help.TermsOfServiceUpdate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpTermsOfServiceUpdateEmpty
```

Public access: `miniproto.raw.types.HelpTermsOfServiceUpdateEmpty`.

## Result family

[`help.TermsOfServiceUpdate`](/reference/telegram/types/results/help-terms-of-service-update/)

## Relationships

- Result family: [`help.TermsOfServiceUpdate`](/reference/telegram/types/results/help-terms-of-service-update/)
- Related constructors: [`help.termsOfServiceUpdate`](/reference/telegram/types/help/terms-of-service-update/)
- Returned by: [`help.getTermsOfServiceUpdate()`](/reference/telegram/functions/help/get-terms-of-service-update/)

[Schema sources](/reference/telegram/#provenance)

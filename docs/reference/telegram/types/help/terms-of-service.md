---
title: "help.termsOfService"
description: "Telegram type help.termsOfService returning help.TermsOfService."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.termsOfService"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 234
schema_source: "tdlib"
constructor_id: "0x780a0310"
---

## Signature

```tl
help.termsOfService#780a0310 flags:# popup:flags.0?true id:DataJSON text:string entities:Vector<MessageEntity> min_age_confirm:flags.1?int = help.TermsOfService;
```

## Result type

`help.TermsOfService`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| popup | flags.0?true | flags.0 | — |  |
| id | DataJSON | — | — |  |
| text | string | — | — |  |
| entities | Vector<MessageEntity> | — | — |  |
| min_age_confirm | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| popup | 0 | Controlled by `flags`; present when this bit is set. |
| min_age_confirm | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpTermsOfService
```

Public access: `miniproto.raw.types.HelpTermsOfService`.

## Result family

[`help.TermsOfService`](/reference/telegram/types/results/help-terms-of-service/)

## Relationships

- Result family: [`help.TermsOfService`](/reference/telegram/types/results/help-terms-of-service/)
- Accepted by: [`auth.authorizationSignUpRequired`](/reference/telegram/types/auth/authorization-sign-up-required/), [`help.termsOfServiceUpdate`](/reference/telegram/types/help/terms-of-service-update/)

[Schema sources](/reference/telegram/#provenance)

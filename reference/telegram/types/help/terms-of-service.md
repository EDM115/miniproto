# help.termsOfService

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/terms-of-service/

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

[`help.TermsOfService`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-terms-of-service.md)

## Relationships

- Result family: [`help.TermsOfService`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-terms-of-service.md)
- Accepted by: [`auth.authorizationSignUpRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization-sign-up-required.md), [`help.termsOfServiceUpdate`](https://edm115.github.io/miniproto/reference/telegram/types/help/terms-of-service-update.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

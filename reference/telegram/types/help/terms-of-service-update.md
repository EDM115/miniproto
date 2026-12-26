# help.termsOfServiceUpdate

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/terms-of-service-update/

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

[`help.TermsOfServiceUpdate`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-terms-of-service-update.md)

## Relationships

- Result family: [`help.TermsOfServiceUpdate`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-terms-of-service-update.md)
- Related constructors: [`help.termsOfServiceUpdateEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/help/terms-of-service-update-empty.md)
- Returned by: [`help.getTermsOfServiceUpdate()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-terms-of-service-update.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

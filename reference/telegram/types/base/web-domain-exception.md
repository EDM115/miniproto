# webDomainException

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-domain-exception/

## Signature

```tl
webDomainException#933ca597 flags:# domain:string url:string title:string favicon:flags.0?long = WebDomainException;
```

## Result type

`WebDomainException`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| domain | string | — | — |  |
| url | string | — | — |  |
| title | string | — | — |  |
| favicon | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| favicon | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebDomainException
```

Public access: `miniproto.raw.types.WebDomainException`.

## Result family

[`WebDomainException`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-domain-exception.md)

## Relationships

- Result family: [`WebDomainException`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-domain-exception.md)
- Accepted by: [`account.webBrowserSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/web-browser-settings.md), [`updateWebBrowserException`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-web-browser-exception.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

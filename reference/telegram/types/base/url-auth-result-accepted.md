# urlAuthResultAccepted

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/url-auth-result-accepted/

## Signature

```tl
urlAuthResultAccepted#623a8fa0 flags:# url:flags.0?string = UrlAuthResult;
```

## Result type

`UrlAuthResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| url | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| url | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UrlAuthResultAccepted
```

Public access: `miniproto.raw.types.UrlAuthResultAccepted`.

## Result family

[`UrlAuthResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/url-auth-result.md)

## Relationships

- Result family: [`UrlAuthResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/url-auth-result.md)
- Related constructors: [`urlAuthResultDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/url-auth-result-default.md), [`urlAuthResultRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/url-auth-result-request.md)
- Returned by: [`messages.acceptUrlAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-url-auth.md), [`messages.requestUrlAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-url-auth.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

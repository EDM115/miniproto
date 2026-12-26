# factCheck

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/fact-check/

## Signature

```tl
factCheck#b89bfccf flags:# need_check:flags.0?true country:flags.1?string text:flags.1?TextWithEntities hash:long = FactCheck;
```

## Result type

`FactCheck`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| need_check | flags.0?true | flags.0 | — |  |
| country | flags.1?string | flags.1 | — |  |
| text | flags.1?TextWithEntities | flags.1 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| need_check | 0 | Controlled by `flags`; present when this bit is set. |
| country | 1 | Controlled by `flags`; present when this bit is set. |
| text | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FactCheck
```

Public access: `miniproto.raw.types.FactCheck`.

## Result family

[`FactCheck`](https://edm115.github.io/miniproto/reference/telegram/types/results/fact-check.md)

## Relationships

- Result family: [`FactCheck`](https://edm115.github.io/miniproto/reference/telegram/types/results/fact-check.md)
- Accepted by: [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md)
- Returned by: [`messages.getFactCheck()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-fact-check.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# langPackDifference

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/lang-pack-difference/

## Signature

```tl
langPackDifference#f385c1f6 lang_code:string from_version:int version:int strings:Vector<LangPackString> = LangPackDifference;
```

## Result type

`LangPackDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_code | string | — | — |  |
| from_version | int | — | — |  |
| version | int | — | — |  |
| strings | Vector<LangPackString> | — | — |  |

## Python binding

```python
from miniproto.raw.types import LangPackDifference
```

Public access: `miniproto.raw.types.LangPackDifference`.

## Result family

[`LangPackDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/lang-pack-difference.md)

## Relationships

- Result family: [`LangPackDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/lang-pack-difference.md)
- Accepted by: [`updateLangPack`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-lang-pack.md)
- Returned by: [`langpack.getDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/langpack/get-difference.md), [`langpack.getLangPack()`](https://edm115.github.io/miniproto/reference/telegram/functions/langpack/get-lang-pack.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

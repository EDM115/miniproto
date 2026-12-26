# messages.historyImportParsed

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/history-import-parsed/

## Signature

```tl
messages.historyImportParsed#5e0fb7b9 flags:# pm:flags.0?true group:flags.1?true title:flags.2?string = messages.HistoryImportParsed;
```

## Result type

`messages.HistoryImportParsed`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pm | flags.0?true | flags.0 | — |  |
| group | flags.1?true | flags.1 | — |  |
| title | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pm | 0 | Controlled by `flags`; present when this bit is set. |
| group | 1 | Controlled by `flags`; present when this bit is set. |
| title | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesHistoryImportParsed
```

Public access: `miniproto.raw.types.MessagesHistoryImportParsed`.

## Result family

[`messages.HistoryImportParsed`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-history-import-parsed.md)

## Relationships

- Result family: [`messages.HistoryImportParsed`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-history-import-parsed.md)
- Returned by: [`messages.checkHistoryImport()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/check-history-import.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

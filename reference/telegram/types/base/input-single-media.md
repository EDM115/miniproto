# inputSingleMedia

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-single-media/

## Signature

```tl
inputSingleMedia#1cc6e91f flags:# media:InputMedia random_id:long message:string entities:flags.0?Vector<MessageEntity> = InputSingleMedia;
```

## Result type

`InputSingleMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| media | InputMedia | — | — |  |
| random_id | long | — | — |  |
| message | string | — | — |  |
| entities | flags.0?Vector<MessageEntity> | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| entities | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputSingleMedia
```

Public access: `miniproto.raw.types.InputSingleMedia`.

## Result family

[`InputSingleMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-single-media.md)

## Relationships

- Result family: [`InputSingleMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-single-media.md)
- Accepted by: [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

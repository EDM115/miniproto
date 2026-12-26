# messages.getVoipModels()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-voip-models/

## Signature

```tl
messages.getVoipModels#208de40b version:int = Vector<VoipModel>;
```

## Result type

`Vector<VoipModel>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetVoipModels
```

Public access: `miniproto.raw.functions.MessagesGetVoipModels`.

## Result family

[`VoipModel`](https://edm115.github.io/miniproto/reference/telegram/types/results/voip-model.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`VoipModel`](https://edm115.github.io/miniproto/reference/telegram/types/results/voip-model.md)
Known selected constructors: [`voipModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/voip-model.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

# messageFwdHeader

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-fwd-header/

## Signature

```tl
messageFwdHeader#4e4df4bb flags:# imported:flags.7?true saved_out:flags.11?true from_id:flags.0?Peer from_name:flags.5?string date:int channel_post:flags.2?int post_author:flags.3?string saved_from_peer:flags.4?Peer saved_from_msg_id:flags.4?int saved_from_id:flags.8?Peer saved_from_name:flags.9?string saved_date:flags.10?int psa_type:flags.6?string = MessageFwdHeader;
```

## Result type

`MessageFwdHeader`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| imported | flags.7?true | flags.7 | — |  |
| saved_out | flags.11?true | flags.11 | — |  |
| from_id | flags.0?Peer | flags.0 | — |  |
| from_name | flags.5?string | flags.5 | — |  |
| date | int | — | — |  |
| channel_post | flags.2?int | flags.2 | — |  |
| post_author | flags.3?string | flags.3 | — |  |
| saved_from_peer | flags.4?Peer | flags.4 | — |  |
| saved_from_msg_id | flags.4?int | flags.4 | — |  |
| saved_from_id | flags.8?Peer | flags.8 | — |  |
| saved_from_name | flags.9?string | flags.9 | — |  |
| saved_date | flags.10?int | flags.10 | — |  |
| psa_type | flags.6?string | flags.6 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| imported | 7 | Controlled by `flags`; present when this bit is set. |
| saved_out | 11 | Controlled by `flags`; present when this bit is set. |
| from_id | 0 | Controlled by `flags`; present when this bit is set. |
| from_name | 5 | Controlled by `flags`; present when this bit is set. |
| channel_post | 2 | Controlled by `flags`; present when this bit is set. |
| post_author | 3 | Controlled by `flags`; present when this bit is set. |
| saved_from_peer | 4 | Controlled by `flags`; present when this bit is set. |
| saved_from_msg_id | 4 | Controlled by `flags`; present when this bit is set. |
| saved_from_id | 8 | Controlled by `flags`; present when this bit is set. |
| saved_from_name | 9 | Controlled by `flags`; present when this bit is set. |
| saved_date | 10 | Controlled by `flags`; present when this bit is set. |
| psa_type | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageFwdHeader
```

Public access: `miniproto.raw.types.MessageFwdHeader`.

## Result family

[`MessageFwdHeader`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-fwd-header.md)

## Relationships

- Result family: [`MessageFwdHeader`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-fwd-header.md)
- Accepted by: [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header.md), [`updateShortChatMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-chat-message.md), [`updateShortMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

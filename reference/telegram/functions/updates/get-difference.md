# updates.getDifference()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-difference/

## Signature

```tl
updates.getDifference#19c2f763 flags:# pts:int pts_limit:flags.1?int pts_total_limit:flags.0?int date:int qts:int qts_limit:flags.2?int = updates.Difference;
```

## Result type

`updates.Difference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pts | int | — | — |  |
| pts_limit | flags.1?int | flags.1 | — |  |
| pts_total_limit | flags.0?int | flags.0 | — |  |
| date | int | — | — |  |
| qts | int | — | — |  |
| qts_limit | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pts_limit | 1 | Controlled by `flags`; present when this bit is set. |
| pts_total_limit | 0 | Controlled by `flags`; present when this bit is set. |
| qts_limit | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import UpdatesGetDifference
```

Public access: `miniproto.raw.functions.UpdatesGetDifference`.

## Result family

[`updates.Difference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-difference.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CDN_METHOD_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/cdn-method-invalid.md) | You can't call this method in a CDN DC. |
| 400 | [`CHANNEL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-invalid.md) | The provided channel is invalid. |
| 400 | [`CHANNEL_PRIVATE`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-private.md) | You haven't joined this channel/supergroup. |
| 400 | [`CHAT_NOT_MODIFIED`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-not-modified.md) | No changes were made to chat information because the new information you passed is identical to the current information. |
| 400 | [`DATE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/date-empty.md) | Date empty. |
| 400 | [`MSG_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-id-invalid.md) | Invalid message ID provided. |
| 400 | [`PERSISTENT_TIMESTAMP_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/persistent-timestamp-empty.md) | Persistent timestamp empty. |
| 400 | [`PERSISTENT_TIMESTAMP_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/persistent-timestamp-invalid.md) | Persistent timestamp invalid. |
| 400 | [`USERNAME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/username-invalid.md) | The provided username is not valid. |
| 400 | [`USER_NOT_PARTICIPANT`](https://edm115.github.io/miniproto/reference/telegram/errors/user-not-participant.md) | You're not a member of this supergroup/channel. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`CHAT_WRITE_FORBIDDEN`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-write-forbidden-403.md) | You can't write in this chat. |
| 500 | [`RANDOM_ID_DUPLICATE`](https://edm115.github.io/miniproto/reference/telegram/errors/random-id-duplicate-500.md) | You provided a random ID that was already used. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`updates.Difference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-difference.md)
Known selected constructors: [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-empty.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md), [`updates.differenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-too-long.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)

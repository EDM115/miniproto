# miniproto.messages

Source: https://edm115.github.io/miniproto/reference/python/miniproto/messages/

## `miniproto.messages`

Parse lightweight message markup and normalize Telegram message responses.

## Types and constants

- [`MessageParseMode`](https://edm115.github.io/miniproto/reference/python/miniproto/messages/messageparsemode.md) — Public attribute `miniproto.messages.MessageParseMode`.

## Classes

- [`ParsedMessageText`](https://edm115.github.io/miniproto/reference/python/miniproto/messages/parsedmessagetext.md) — Rendered message text and UTF-16-indexed MTProto entities.

## Functions

- [`parse_message_text()`](https://edm115.github.io/miniproto/reference/python/miniproto/messages/parse-message-text.md) — Render the supported lightweight Markdown delimiters into MTProto entities.
- [`make_random_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/messages/make-random-id.md) — Return a non-zero random 63-bit client message identifier.
- [`message_from_send_result()`](https://edm115.github.io/miniproto/reference/python/miniproto/messages/message-from-send-result.md) — Normalize a send response, retaining supplied values when Telegram omits a message.
- [`message_from_raw()`](https://edm115.github.io/miniproto/reference/python/miniproto/messages/message-from-raw.md) — Convert a raw Telegram message using `fallback_peer` for unknown peer forms.
- [`message_from_update_result()`](https://edm115.github.io/miniproto/reference/python/miniproto/messages/message-from-update-result.md) — Normalize an update response or create a fallback message when none is present.
- [`messages_from_history_result()`](https://edm115.github.io/miniproto/reference/python/miniproto/messages/messages-from-history-result.md) — Convert only concrete raw messages from a history result in source order.

# miniproto.messages.message_from_update_result()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/messages/message-from-update-result/

## `miniproto.messages.message_from_update_result()`

```python
message_from_update_result(result: object, *, fallback_peer: Peer, fallback_text: str, entities: Iterable[object] = (), message_id: int | None = None, schedule_date: int | None = None, quick_reply_shortcut_id: int | None = None) -> Message
```

Normalize an update response or create a fallback message when none is present.

The fallback uses the supplied message ID (or `0`) and current UTC time, preserving submitted text
and entities for response forms that do not carry a message object.

**Parameters:**

- **result** (<code>object</code>) – Raw update or response container to inspect.
- **fallback_peer** (<code>[Peer](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md)</code>) – Peer used when no concrete message is found.
- **fallback_text** (<code>str</code>) – Submitted text used by the synthetic fallback.
- **entities** (<code>Iterable[object]</code>) – Submitted entities used if Telegram omits entities and the text is unchanged.
- **message_id** (<code>int | None</code>) – Expected ID for an edited message.
- **schedule_date** (<code>int | None</code>) – Requested date for edits to a scheduled message.
- **quick_reply_shortcut_id** (<code>int | None</code>) – ID of the shortcut containing the message being edited.

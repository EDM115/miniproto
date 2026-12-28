# 5. Add Done buttons

Source: https://edm115.github.io/miniproto/tutorial/buttons/

Imagine two tasks with identical labels. The first is complete. An older copy of the message still has both buttons. A tap on that first button must leave the other task alone. That's why `panel()` puts a stable database ID in each callback.

## Build the markup

Save `try_buttons.py` and run `uv run python try_buttons.py`. No account is needed.

```python title="try_buttons.py"
from miniproto.raw import functions, types

action = types.InlineButtonTypeCallback(data=b"done:21")
button = types.KeyboardInlineButton(text="Done · 21", type=action)
row = types.KeyboardInlineButtonRow(buttons=(button,))
keyboard = types.ReplyInlineMarkup(rows=(row,))
answer = functions.MessagesSetBotCallbackAnswer(query_id=812, cache_time=0)
assert types.ReplyInlineMarkup.deserialize(keyboard.serialize()) == keyboard
assert type(answer).deserialize(answer.serialize()).query_id == 812
print(keyboard.rows[0].buttons[0].type.data.decode("ascii"))
```

The first object is the **action**. The second object supplies its label. Rows determine layout. The outer markup attaches to `send_message(..., reply_markup=keyboard)` or `edit_message(...)`. These are the [generated constructors for this layer](https://edm115.github.io/miniproto/reference/telegram/types.md). Older examples online may use different button types.  
`panel()` shows the first eight open tasks and mentions `/export` when more are waiting. This keeps messages short even when tasks contain emoji. Completing a visible task makes room for the next one.

## A callback has two IDs

A tap on a normal bot message arrives as [updateBotCallbackQuery](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-callback-query.md). Its `query_id` identifies this tap. Its `msg_id` identifies the message that displayed the button. Acknowledge the first, edit the second.  
Follow `handle_button()` in [the source](https://edm115.github.io/miniproto/tutorial/source.md).

1. Require `PeerUser` and check that both the sender and private peer match the owner. Treat callback data as untrusted bytes. A full match for `done:` followed by a bounded positive integer rejects partial, oversized and invalid data.
2. Send [messages.setBotCallbackAnswer()](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-callback-answer.md) promptly with `retry=False`, even when denying an action. This lets Telegram stop the progress indicator. The empty answer makes no promise that storage succeeded.
3. For an accepted tap, mark the task done within the owner's database scope. Rebuild the text and keyboard from the committed rows.
4. Edit `query.msg_id` in `Peer(id=store.owner, kind="user")`. The bot knows this is a private user even when its peer cache is empty. When the list is empty, passing an empty keyboard removes the buttons.

If the content already matches, Telegram can return `MESSAGE_NOT_MODIFIED`. The example handles precisely this case and propagates other failures. A repeated tap changes no additional task.  
Only the tapped message gets edited. Earlier copies of the checklist can stay visible. A new `/list` always shows the current rows. Inline-mode messages sent through another chat use a different [callback flow](https://core.telegram.org/api/bots/buttons) outside this example.  
Next, [export every open task](https://edm115.github.io/miniproto/tutorial/export.md).

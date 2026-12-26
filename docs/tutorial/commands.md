---
title: "3. Handle commands"
description: "Trace an incoming message, check its sender, register an asynchronous handler and add a private command."
slug: /tutorial/commands/
generated: false
---

Send `/help` to your bot. This chapter follows that single message from Telegram to the line that replies. You'll then add `/ping` to your own copy.

## Register before connecting

The program calls `client.on(Update)` before it enters the client context. A connected client may start recovering updates immediately. Waiting until after connection to register a callback can leave an earlier event in the iterator queue.  
Here is a complete, read-only observer. Save it as `observe.py` and stop the checklist process before running `uv run --env-file .env python observe.py`. It uses the login you created in the previous lesson. Send `/help` once, then stop the observer. It consumes events without updating your list.

```python title="observe.py"
import asyncio
import os
from contextlib import suppress
from pathlib import Path

from miniproto import Client, ClientConfig, NewMessage, event_loop


async def main() -> None:
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_path=Path(".checklist/session.sqlite"),
    )
    client = Client(config)
    owner = int(os.environ["CHECKLIST_OWNER_ID"])
    ready = asyncio.Event()

    @client.on(NewMessage)
    async def observe(event: NewMessage) -> None:
        await ready.wait()
        message = event.message
        if message and message.peer.kind == "user" and message.peer.id == owner:
            print("Private message received", flush=True)

    async with client:
        if not await client.is_authorized():
            raise RuntimeError("Run the identify step first")
        me = await client.get_me(refresh=True)
        if not me.is_bot or me.id != int(os.environ["MINIPROTO_BOT_TOKEN"].split(":")[0]):
            raise RuntimeError("Check the session directory")
        ready.set()
        await client.wait_for_updates()


with suppress(KeyboardInterrupt):
    event_loop.run(main())
```

The function passed to `on()` is a handler. `NewMessage` is a normalized update with a `message` field. `Update` is the base type. The checklist registers for `Update` because a button press can arrive without a new message. You can still inspect the exact Telegram constructor in `update.raw`.  
`asyncio.Event` starts closed. An early handler waits at `ready.wait()` until the identity check succeeds. `wait_for_updates()` keeps the program alive and reports a terminal failure of the update task.

## Decide who can issue commands

The observer only counts private events. A command that changes data needs stricter checks. Open `handle()` in [the bot](./source.md). Follow its early returns in order.

1. Route a callback to `handle_button()`, which validates its own sender.
2. Require a new private user message and a recognized raw message shape. Ignore outgoing messages, forwards and messages sent through another bot.
3. If Telegram supplied an explicit sender, require it to match the private peer. In identify mode, only observe `/id`.
4. Match the private peer to `CHECKLIST_OWNER_ID`. Only then parse the command.

The peer identifies a conversation. In a group, many people can write to the same conversation. Moving this bot into a group requires a separate policy for sender identity, group membership and ownership.

## Add a command

In `handle()`, replace the two lines that handle `/start` and `/help` with the following lines, keeping the indentation and the existing `elif` branches underneath.

```python
if command == "/ping":
    await client.send_message(peer, "Pong")
elif command in {"/start", "/help"}:
    await client.send_message(peer, HELP)
```

Restart `checklist_bot.py` in normal mode. A private `/ping` should get `Pong`. A forwarded command should do nothing. The reply uses the peer from the update, which keeps the conversation type and the ID together.  
A handler can `await` without blocking the network loop. Handlers still run in order, so a long task delays the following commands. Next, [store tasks without blocking the loop](./storage.md).

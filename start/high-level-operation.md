# First High-Level Operation

Source: https://edm115.github.io/miniproto/start/high-level-operation/

Use a test bot and a private conversation you control. A Telegram bot cannot initiate a private conversation. Open it in Telegram and tap **Start** first. Get your numeric user ID from the [identify step](https://edm115.github.io/miniproto/tutorial/connect.md). Keep your bot and user IDs separate.

## Send a message to yourself from the bot

Stop any other process using this session. Set the five variables from the [connection lesson](https://edm115.github.io/miniproto/tutorial/connect.md) and run this program from the bot's working directory. It uses the encrypted bot session created in that lesson and sends one message.

```python title="send_one.py"
import os
from pathlib import Path

from miniproto import Client, ClientConfig, Peer, event_loop


async def main() -> None:
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_path=Path(".checklist/session.sqlite"),
    )
    target = Peer(id=int(os.environ["CHECKLIST_OWNER_ID"]), kind="user")
    async with Client(config) as client:
        if not await client.is_authorized():
            raise RuntimeError("Run the identify step first")
        me = await client.get_me(refresh=True)
        if not me.is_bot or me.id != int(os.environ["MINIPROTO_BOT_TOKEN"].split(":")[0]):
            raise RuntimeError("Unexpected bot session")
        sent = await client.send_message(target, "Tea is ready")
        print("Message ID", sent.id)


event_loop.run(main())
```

Run `uv run --env-file .env python send_one.py` if you use the tutorial environment file. You should see a message in your private conversation. The returned [Message](https://edm115.github.io/miniproto/reference/python/miniproto/types/message.md) holds the ID, peer, text and optional raw result. Treat a zero ID as an unresolved result. Avoid editing or deleting until you have a concrete ID.

## Why pass a Peer?

An incoming message already contains its `peer`. Pass it straight to `send_message()` to reply in the same conversation. When you only have a positive number, specifying `kind="user"` removes the ambiguity between a user, a group and a channel. A user account also needs Telegram's addressing information. See [resolving peers](https://edm115.github.io/miniproto/guides/peers.md).

## When is it safe to continue?

A `quick_ack_callback` can tell you when the transport acknowledges a packet. Await the RPC for its result. If the connection drops after a write and you cannot establish what happened, reconcile the outcome before sending the same message again. Read [transport reliability](https://edm115.github.io/miniproto/concepts/transport-reliability.md) for retry behavior.  
Next, [make a raw Telegram call](https://edm115.github.io/miniproto/start/raw-api.md) or [listen for commands](https://edm115.github.io/miniproto/tutorial/commands.md).

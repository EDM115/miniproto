# Five-Minute Quickstart

Source: https://edm115.github.io/miniproto/start/quickstart/

You'll ask Telegram for the identity of a bot you control. No chat or recipient is needed. If you have no credentials yet, [run the offline demo](https://edm115.github.io/miniproto/tutorial/run-locally.md) or [set up a test bot](https://edm115.github.io/miniproto/tutorial/connect.md).

## Save the program

After [installation](https://edm115.github.io/miniproto/start/installation.md), supply `MINIPROTO_API_ID`, `MINIPROTO_API_HASH` and `MINIPROTO_BOT_TOKEN` through the environment. Save the following as `whoami.py`.

```python title="whoami.py"
import os

from miniproto import Client, ClientConfig, InMemorySessionStorage, event_loop


async def main() -> None:
    token = os.environ["MINIPROTO_BOT_TOKEN"]
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_storage=InMemorySessionStorage(),
    )
    async with Client(config) as client:
        await client.sign_in_bot(token)
        me = await client.get_me(refresh=True)
        if not me.is_bot or me.id != int(token.split(":")[0]):
            raise RuntimeError("Unexpected account")
        print(f"Connected as bot {me.id}")


if __name__ == "__main__":
    event_loop.run(main())
```

## Run it

```sh
uv run python whoami.py
```

If you're using a local `.env`, use `uv run --env-file .env python whoami.py`. In an activated pip environment, run `python whoami.py` with the variables already set.  
Expect `Connected as bot` followed by the bot's numeric ID. No token, API hash or session key should appear. `KeyError` at startup usually means the current process hasn't received a required variable. If a network or RPC error occurs, see [troubleshooting](https://edm115.github.io/miniproto/guides/troubleshooting.md).

## What the three calls do

- `async with Client(config)` opens the client lifecycle and arranges cleanup on exit. Network senders are acquired as needed.
- `sign_in_bot()` authorizes this session using your token. `get_me(refresh=True)` requests a current account identity.
- `event_loop.run()` owns the program's event loop. In a notebook or inside a running async application, call `await main()` directly. [Event-loop ownership](https://edm115.github.io/miniproto/guides/event-loop-ownership.md) explains why.

The in-memory session disappears when the process exits. Repeated runs create fresh sessions. For regular use, [keep an encrypted login](https://edm115.github.io/miniproto/start/authentication.md) or [build a bot that responds to commands](https://edm115.github.io/miniproto/tutorial.md).

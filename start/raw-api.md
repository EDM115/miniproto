# First Raw Call

Source: https://edm115.github.io/miniproto/start/raw-api/

Every Telegram method has a wire name and a generated Python class. For example, [help.getConfig()](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-config.md) becomes `functions.HelpGetConfig`. The method returns a [Config](https://edm115.github.io/miniproto/reference/telegram/types/base/config.md) containing the current data center and connection options.

## Try the request offline

```python
from miniproto.raw import functions

request = functions.HelpGetConfig()
wire = request.serialize()
assert len(wire) == 4
assert functions.HelpGetConfig.deserialize(wire) == request
print(wire.hex())
```

The four bytes carry the constructor ID in little-endian order. This particular request has no arguments. The bytes are the method body. A real request also needs the MTProto envelope and transport framing.

## Ask Telegram for the current data center

Set your [application credentials](https://edm115.github.io/miniproto/start/installation.md) and run this as `uv run python get_config.py`. It uses a temporary in-memory session. This method works before a user or bot signs in.

```python title="get_config.py"
import os

from miniproto import Client, ClientConfig, InMemorySessionStorage, event_loop
from miniproto.auth.bootstrap import ensure_auth_key
from miniproto.raw import functions, types


async def main() -> None:
    storage = InMemorySessionStorage()
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_storage=storage,
        auto_refresh_dc_options=False,
    )
    await ensure_auth_key(config, storage)
    async with Client(config) as client:
        result = await client.invoke(functions.HelpGetConfig())
        if not isinstance(result, types.Config):
            raise RuntimeError("Unexpected configuration result")
        print("Connected DC", result.this_dc)
        print("Advertised endpoints", len(result.dc_options))


event_loop.run(main())
```

Call `ensure_auth_key()` before connecting a fresh session without a login. This stores a transport key in memory. Signing in normally takes care of this step for you. `Client.invoke()` wraps the first request with the client information and current layer, then validates and decodes the response. Leave wrapping to the client for ordinary calls. Use `client.refresh_dc_options()` when your goal is to refresh the managed routing table.

## Adapt this pattern

Find a method in the [raw API reference](https://edm115.github.io/miniproto/reference/telegram/functions.md), copy its Python import and inspect its required fields, optional flag groups, return types and known errors. Telegram decides which account types can use it. A generated class means the method exists in the pinned schema.  
For method wrappers, flood waits and safe concurrency, continue with [raw API concepts](https://edm115.github.io/miniproto/concepts/raw-api.md). To build something end to end, start [the bot tutorial](https://edm115.github.io/miniproto/tutorial.md).

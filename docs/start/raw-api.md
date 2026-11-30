---
title: First Raw Call
description: Construct a generated TL request and send it through Client.invoke().
slug: /start/raw-api/
generated: false
---

The generated raw API exposes Telegram constructors and functions as Python classes. `Client.invoke()` requires a connected client, creates its sender lazily and returns the decoded raw response.

```python
import os

from miniproto import Client, ClientConfig, InMemorySessionStorage, event_loop
from miniproto.raw import functions


async def main() -> None:
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_storage=InMemorySessionStorage(),
    )
    async with Client(config) as client:
        result = await client.invoke(functions.HelpGetConfig())
        print(result.this_dc)


event_loop.run(main())
```

Set the API credentials from [Installation](./installation.md). The program prints the ID of the connected data center. The [raw API guide](../concepts/raw-api.md) covers concurrency, retries and return types.

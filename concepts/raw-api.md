# Raw API

Source: https://edm115.github.io/miniproto/concepts/raw-api/

Use `Client.invoke()` for Telegram methods without a high-level helper. Each generated request class accepts the fields in its [Telegram function reference](https://edm115.github.io/miniproto/reference/telegram/functions.md). Inside a connected client:

```python
from miniproto.raw import functions

config = await client.invoke(functions.HelpGetConfig())
print(config.this_dc)
```

The Python bindings load request and constructor classes when you access them. The generated stubs expose their signatures to type checkers. Look up the [schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance) for the pinned inputs, layer and source differences.

## Wire types and flags

Use the field type from the [pinned layer](https://edm115.github.io/miniproto/reference/telegram.md#provenance). Telegram can assign a single flag to several fields. Supply every associated value or leave the group absent. A flag-only `true` field occupies a bit, while an ordinary `Bool` carries a value on the wire. The generator validates shared bits and nested result types when serializing.  
A TL `Vector` needs an element type from its surrounding field or RPC. An untyped vector cannot decode itself. Use the generated parent class or a typed vector reader. When Telegram returns a constructor that the installed schema doesn't know, look up [layer compatibility](https://edm115.github.io/miniproto/concepts/protocol-coverage.md) before interpreting those bytes.  
The Python bindings create classes on first access, including those within a loaded shard. Use the documented module exports and generated type stubs. The contents of a module's dictionary before first access are an incomplete inventory.

## Retries and acknowledgements

`invoke()` applies the client's timeout, migration, retry and flood-wait policies. A `stats.*` request can follow one statistics-DC redirect using a secondary connection. Raw file RPCs expose `FileMigrate`, while the high-level transfer methods follow file migrations. Set `retry=True` on writes only when the operation is idempotent or Telegram deduplicates it. A transport quick acknowledgement reports that Telegram received the packet. Await the RPC to obtain its result.  
A plain method can renew an explicitly rejected [file reference](https://edm115.github.io/miniproto/guides/media.md#handle-an-album-rejection). The original raw instance stays unchanged. Set `refresh_file_references=False` when you want the rejection returned directly.

## Bound concurrent calls

`ClientConfig.max_pending_rpcs` sets the maximum number of outstanding RPCs per sender (512 by default). Once all slots are occupied, another call immediately raises `PendingRpcLimitExceeded`. Limit concurrent work at the caller and leave room for other operations on the same client. For example, process independent reads in batches:

```python
import asyncio
from itertools import batched

for batch in batched(requests, 32):
    replies = await asyncio.gather(*(client.invoke(request) for request in batch))
    for reply in replies:
        await handle_reply(reply)
```

For Telegram's parameter flags, return types and known exceptions, browse the [raw reference](https://edm115.github.io/miniproto/reference/telegram.md).

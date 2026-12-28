# Architecture and data flow

Source: https://edm115.github.io/miniproto/concepts/architecture/

An application can use `client.send_message()` or pass a generated request to `client.invoke()`. The high-level method resolves a peer, prepares the text and constructs a raw request. From that point the two paths share the same invocation machinery.

## The request path

```text
Application
   ↓
Client helper or Client.invoke
   ↓
Route selection and retry policy
   ↓
TL serialization and first-request initialization
   ↓
MTProto sender, message ID, sequence and pending RPC
   ↓
Encrypted envelope, with optional ACKs
   ↓
Framed TCP or WebSocket stream, or HTTP body
   ↓
Telegram data center
```

The sender reads replies, validates them and matches each `rpc_result` to its original request. A single packet can contain several results alongside service messages and unsolicited updates. The receive loop stays separate from your handler work. A quick acknowledgement can precede the RPC result.

## State beside the request path

Session storage persists authorization, DC options, account identity, observed peers, update cursors, salts and metadata. Encrypted SQLite is the default. Explicit in-memory storage suits tests and disposable runs. Updates, peer changes and authorization state share an atomic mutation interface so concurrent writes can preserve unrelated changes. [Inside the peer cache](https://edm115.github.io/miniproto/blog/peer-cache.md) shows why the amount of work depends on the state a caller requests.  
A media transfer uses independent sender lanes. Each upload or download registers with a scheduler for its DC and direction. An optional [shared byte budget](https://edm115.github.io/miniproto/guides/media.md#scheduling-and-fairness) can also cover several clients. A transfer to another DC has its own authorization lifecycle and does not move ordinary requests with it.

## Who owns the lifecycle?

| Component           | Responsibility                                                                              |
| ------------------- | ------------------------------------------------------------------------------------------- |
| Application         | Event loop, durable application state, authorization policy and side effects                |
| `Client`            | Session storage, senders, update recovery, media lanes, routes and disconnect               |
| Sender              | Message IDs, outstanding RPCs, acknowledgements, service procedures and connection recovery |
| Codec and transport | Binary encoding, encryption, integrity checks, stream framing and deadlines                 |

`async with Client(config)` connects on entry and disconnects on exit. Signed-in sessions can perform recovery during startup. The client creates senders as requests require them. Disconnect closes the supplied storage as well as network resources. Use a fresh client and open storage for a later run.  
Use `event_loop.run()` for a script that owns its loop. In a notebook or service, await the coroutine in the existing loop. See [event-loop ownership](https://edm115.github.io/miniproto/guides/event-loop-ownership.md), [transport reliability](https://edm115.github.io/miniproto/concepts/transport-reliability.md) and [update recovery](https://edm115.github.io/miniproto/guides/updates.md).

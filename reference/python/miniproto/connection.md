# miniproto.connection

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/

## `miniproto.connection`

Public MTProto connection, sender and transport primitives.

## Classes

- [`MTProtoSender`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/mtprotosender.md) — Manage a concurrent encrypted MTProto session over a reconnecting transport.
- [`PendingRequest`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/pendingrequest.md) — Internal state retained for one unresolved request and its resend aliases.
- [`QuickAckReceipt`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/quickackreceipt.md) — Early transport-acknowledgement metadata for one encrypted send attempt.
- [`SenderState`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/senderstate.md) — Snapshot of sender liveness and pending RPC capacity.
- [`ConnectionEndpoint`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md) — Validated TCP destination for an MTProto transport.
- [`Transport`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport.md) — Asynchronous MTProto framed-byte transport contract.
- [`TransportClosed`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transportclosed.md) — Raised when a transport operation is attempted on a closed connection.
- [`TransportError`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md) — Raised when an MTProto transport cannot complete an operation.
- [`TransportTimeout`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporttimeout.md) — Raised when a transport read or write exceeds its configured deadline.

## Types and constants

- [`StreamConnector`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamconnector.md) — Public attribute `miniproto.connection.transport.StreamConnector`.

## Functions

- [`open_transport()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/open-transport.md) — Construct, connect and return the transport matching `config.mode`.

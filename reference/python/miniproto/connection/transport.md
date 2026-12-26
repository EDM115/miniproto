# miniproto.connection.transport

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/

## `miniproto.connection.transport`

Asyncio stream transports, proxy negotiation, deadlines and MTProto framing.

## Classes

- [`TransportError`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md) — Raised when an MTProto transport cannot complete an operation.
- [`TransportClosed`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transportclosed.md) — Raised when a transport operation is attempted on a closed connection.
- [`TransportTimeout`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporttimeout.md) — Raised when a transport read or write exceeds its configured deadline.
- [`ConnectionEndpoint`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md) — Validated TCP destination for an MTProto transport.
- [`Transport`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport.md) — Asynchronous MTProto framed-byte transport contract.
- [`StreamTransportBase`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase.md) — Shared asyncio-stream implementation for framed MTProto TCP transports.

## Types and constants

- [`StreamPair`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streampair.md) — Public attribute `miniproto.connection.transport.StreamPair`.
- [`StreamConnector`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamconnector.md) — Public attribute `miniproto.connection.transport.StreamConnector`.

## Functions

- [`default_stream_connector()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/default-stream-connector.md) — Open the configured direct or proxied TCP stream.
- [`open_transport()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/open-transport.md) — Construct, connect and return the transport matching `config.mode`.
- [`read_exactly_bounded()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/read-exactly-bounded.md) — Read an exact bounded frame body from an asyncio stream.
- [`raise_transport_error_frame()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/raise-transport-error-frame.md) — Raise the domain exception corresponding to a negative transport code.

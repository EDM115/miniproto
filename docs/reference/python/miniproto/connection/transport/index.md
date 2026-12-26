---
title: "miniproto.connection.transport"
description: "Asyncio stream transports, proxy negotiation, deadlines and MTProto framing."
generated: true
editUrl: false
language: "python"
kind: "module"
qualified_name: "miniproto.connection.transport"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport`

Asyncio stream transports, proxy negotiation, deadlines and MTProto framing.

## Classes

- [`TransportError`](./transporterror/) — Raised when an MTProto transport cannot complete an operation.
- [`TransportClosed`](./transportclosed/) — Raised when a transport operation is attempted on a closed connection.
- [`TransportTimeout`](./transporttimeout/) — Raised when a transport read or write exceeds its configured deadline.
- [`ConnectionEndpoint`](./connectionendpoint/) — Validated TCP destination for an MTProto transport.
- [`Transport`](./transport/) — Asynchronous MTProto framed-byte transport contract.
- [`StreamTransportBase`](./streamtransportbase/) — Shared asyncio-stream implementation for framed MTProto TCP transports.

## Types and constants

- [`StreamPair`](./streampair/) — Public attribute `miniproto.connection.transport.StreamPair`.
- [`StreamConnector`](./streamconnector/) — Public attribute `miniproto.connection.transport.StreamConnector`.

## Functions

- [`default_stream_connector()`](./default-stream-connector/) — Open the configured direct or proxied TCP stream.
- [`open_transport()`](./open-transport/) — Construct, connect and return the transport matching `config.mode`.
- [`read_exactly_bounded()`](./read-exactly-bounded/) — Read an exact bounded frame body from an asyncio stream.
- [`raise_transport_error_frame()`](./raise-transport-error-frame/) — Raise the domain exception corresponding to a negative transport code.

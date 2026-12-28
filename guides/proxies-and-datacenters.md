# Transports, proxies and data centers

Source: https://edm115.github.io/miniproto/guides/proxies-and-datacenters/

Start with `TransportConfig()` for ordinary use. It selects a direct TCP connection with abridged framing. If your network requires a different route, choose the [Telegram transport](https://core.telegram.org/mtproto/transports) and any proxy separately.

## Select a protocol

| `protocol`            | Framing and behavior                                                         | Installation     |
| --------------------- | ---------------------------------------------------------------------------- | ---------------- |
| `"tcp"`               | Abridged, intermediate, padded intermediate or full                          | Standard         |
| `"ws"` or `"wss"`     | An obfuscated MTProto stream over binary WebSocket messages, with TLS on WSS | `miniproto[web]` |
| `"http"` or `"https"` | HTTP POST bodies with a dedicated long poll, with TLS on HTTPS               | `miniproto[web]` |

The web extra adds `h11` and `wsproto`. Install it with `uv add 'miniproto[web]'`. Here's a complete way to change the transport of the [configuration request](https://edm115.github.io/miniproto/start/raw-api.md).

```python
import os

from miniproto import Client, ClientConfig, InMemorySessionStorage, TransportConfig, event_loop
from miniproto.raw import functions


async def main() -> None:
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_storage=InMemorySessionStorage(),
        transport=TransportConfig(protocol="wss", mode="tcp_intermediate"),
    )
    async with Client(config) as client:
        response = await client.invoke(functions.HelpGetConfig())
        print(response.this_dc)


event_loop.run(main())
```

For TCP or WebSocket, `mode` selects the [MTProto frame format](https://core.telegram.org/mtproto/mtproto-transports). The stream can fragment a Telegram packet across several reads, or carry several packets in one read.

| Mode                      | Length and integrity framing                          | Quick ACK |
| ------------------------- | ----------------------------------------------------- | --------- |
| `tcp_abridged`            | Compact word count                                    | Yes       |
| `tcp_intermediate`        | Four-byte length                                      | Yes       |
| `tcp_padded_intermediate` | Four-byte length with randomized transport padding    | Yes       |
| `tcp_full`                | Total length, per-direction sequence number and CRC32 | No        |

Use `tcp_full` only on unobfuscated TCP. HTTP and HTTPS ignore `mode` and use HTTP message boundaries. Neither accepts a quick ACK request. The sender reserves a long-poll socket so an RPC can complete on a later response even when the ordinary POST returned only a receipt. A failing HTTP status becomes a transport error.  
TLS checks the certificate chain and destination hostname. Managed secure web endpoints use Telegram's regional hostnames. Filters or proxy rules must allow those hosts. Telegram's test and production environments have different paths and trusted keys. If an endpoint returns a mismatched key, stop and inspect the route.

## Configure a proxy or obfuscation

```python
import os

from miniproto import TransportConfig

direct = TransportConfig(mode="tcp_padded_intermediate", obfuscated=True)
tunnel = TransportConfig(proxy="socks5://proxy.example.net:1080")
private_proxy = TransportConfig(proxy=os.environ["TELEGRAM_PROXY_URL"])
```

- `socks://` and `socks5://` negotiate SOCKS5. `http://` and `https://` negotiate a CONNECT tunnel. The latter establishes verified TLS to the proxy before sending credentials. A plain HTTP tunnel exposes the proxy exchange on that link.
- `mtproxy://host:port?secret=…` selects MTProxy over TCP. Supply a 16-byte secret as 32 hexadecimal characters. A `dd` prefix selects padded intermediate framing. Fake-TLS `ee` secrets are unsupported. Never put a real proxy URL in a log, command history or example file.
- `obfuscated=True` enables direct TCP transport obfuscation. WebSocket always uses it. HTTP and HTTPS reject it. Obfuscation changes the appearance of a connection. Authentication and confidentiality still rely on MTProto and, where selected, TLS.

A proxy address and a protocol are separate settings. `TransportConfig(proxy="https://proxy.example.net")` still uses the default TCP protocol to Telegram. `TransportConfig(protocol="https")` makes MTProto requests over HTTPS without requiring a proxy.

## How routes stay current

The primary DC defaults to 2 in production. `test_mode=True` selects a separate environment. Never share credentials or session databases between environments. With default bootstrap or imported Telegram routes, the client can refresh its configuration on startup after key establishment, at expiry, after a configuration update and on a missing route. Concurrent callers share the refresh. A temporary lookup failure can leave a usable previous list in service.  
A custom endpoint list stays pinned by default. This is important for local test servers. Set `auto_refresh_dc_options=False` to disable automatic discovery or `True` to opt in on custom endpoints. To force a refresh yourself on a connected client, call [refresh_dc_options](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/refresh-dc-options.md). It updates the stored route list. Use `help.getConfig()` via `invoke()` when you just want to inspect a reply.  
The selector honors eligible IPv6 and static routes, transport restrictions and media-only endpoints. The default preferences can change as Telegram sends fresh configuration.

## What migrates

- **Primary account** · The client prepares the target key and transfers an existing login when required. It activates the target DC, key and salt together. A failed transfer keeps the previous account state usable.
- **File** · A high-level file migration follows the specified DC on a media lane. Lanes prefer a media endpoint where available. Fresh foreign authorizations are shared for the same login, DC and key generation.
- **CDN** · A redirect uses separate edge routes and keys obtained through the origin. No user login is imported into a CDN. See [verified CDN transfers](https://edm115.github.io/miniproto/guides/media.md#cdn).
- **Business bot** · [get_business_connection](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/get-business-connection.md) resolves the current descriptor. A wrapped business request goes to its designated DC. The application still checks enabled status and granted rights.

For reconnects, error handling and safe replay, continue with [transport reliability](https://edm115.github.io/miniproto/concepts/transport-reliability.md).

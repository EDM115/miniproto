"""Resolve Telegram's web transport URIs and establish verified TLS over an optional proxy tunnel."""

from __future__ import annotations

import asyncio
import ssl
from dataclasses import replace
from functools import lru_cache

from miniproto.config import TransportConfig
from miniproto.connection.transport import ConnectionEndpoint, StreamConnector, StreamPair, TransportError

_WEB_DC_NAMES = {1: "pluto", 2: "venus", 3: "aurora", 4: "vesta", 5: "flora"}


def web_destination(endpoint: ConnectionEndpoint, protocol: str) -> tuple[ConnectionEndpoint, str, str]:
    """Select an IP for plain web traffic and a Telegram DC domain for authenticated TLS

    Args:
        endpoint: Physical Telegram route and optional logical datacenter information.
        protocol: HTTP, HTTPS, WS or WSS in lowercase.
    """
    if endpoint.secret is not None:
        raise TransportError("web transport cannot use an obfuscated-only TCP address")
    tls = protocol in {"https", "wss"}
    path = "/apis" if protocol in {"ws", "wss"} else "/api"
    if endpoint.dc_id is not None:
        if tls:
            name = _WEB_DC_NAMES.get(endpoint.dc_id)
            if name is None:
                raise TransportError("Telegram has no TLS web hostname for this datacenter")
            suffix = "-1" if endpoint.media_only else ""
            endpoint = replace(endpoint, host=f"{name}{suffix}.web.telegram.org", port=443)
            # Telegram's secure frontends use the web paths, plain IP sockets use the shorter paths
            path = "/apiws" if protocol == "wss" else "/apiw" if endpoint.test_mode else "/apiw1"
            if endpoint.test_mode:
                path += "_test"
        else:
            if endpoint.this_port_only and endpoint.port != 80:
                raise TransportError("the Telegram endpoint prohibits switching to web port 80")
            endpoint = replace(endpoint, port=80)
    host = endpoint.host
    if not host.isascii() or any(char in host for char in "/?#@\\"):
        raise TransportError("invalid web transport hostname")
    if ":" in host and not host.startswith("["):
        host = f"[{host}]"
    if endpoint.port != (443 if tls else 80):
        host = f"{host}:{endpoint.port}"
    return endpoint, host, path


@lru_cache(maxsize=1)
def _tls_context() -> ssl.SSLContext:
    """Reuse the default verified trust store and negotiate only HTTP/1.1"""
    context = ssl.create_default_context()
    context.set_alpn_protocols(["http/1.1"])
    return context


async def open_web_stream(
    endpoint: ConnectionEndpoint, config: TransportConfig, connector: StreamConnector
) -> StreamPair:
    """Open one socket and complete TLS and the WebSocket upgrade as needed

    Args:
        endpoint: Logical datacenter route or explicit low-level web address.
        config: Transport selection, proxy settings and operation deadlines.
        connector: Direct or proxy-aware TCP stream opener.
    """
    target, host, path = web_destination(endpoint, config.protocol)
    async with asyncio.timeout(config.connect_timeout):
        context = await asyncio.to_thread(_tls_context) if config.protocol in {"https", "wss"} else None
        reader, writer = await connector(target, config)
        try:
            if context is not None:
                await writer.start_tls(
                    context, server_hostname=target.host, ssl_handshake_timeout=config.connect_timeout
                )
            if config.protocol in {"ws", "wss"}:
                from miniproto.connection.websocket import upgrade_websocket

                return await upgrade_websocket(reader, writer, host=host, path=path, config=config)
            return reader, writer
        except BaseException as exc:
            writer.transport.abort()
            if isinstance(exc, OSError) and not isinstance(exc, TransportError | TimeoutError):
                raise TransportError("web transport TLS or upgrade failed") from exc
            raise

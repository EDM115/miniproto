"""Normalize and select Telegram data-center connection options."""

from __future__ import annotations

import os
from collections.abc import Iterable, Mapping
from typing import TYPE_CHECKING, Protocol

from miniproto.session.models import DCOption

if TYPE_CHECKING:
    from miniproto.config import TransportConfig


class RawDCOption(Protocol):
    """Structural interface for raw Telegram ``dcOption`` values."""

    id: int
    ip_address: str
    port: int
    ipv6: bool
    media_only: bool
    cdn: bool
    tcpo_only: bool
    static: bool
    secret: bytes | None


TEST_DC_OPTIONS: tuple[DCOption, ...] = tuple(
    DCOption(id=dc_id, ip_address=f"test-dc-{dc_id}.telegram.local", port=443, static=True) for dc_id in range(1, 6)
)

PRODUCTION_DC_OPTIONS: tuple[DCOption, ...] = (
    DCOption(id=1, ip_address="149.154.175.50", port=443, static=True),
    DCOption(id=2, ip_address="149.154.167.50", port=443, static=True),
    DCOption(id=2, ip_address="149.154.167.51", port=443, static=True),
    DCOption(id=2, ip_address="95.161.76.100", port=443, static=True),
    DCOption(id=3, ip_address="149.154.175.100", port=443, static=True),
    DCOption(id=4, ip_address="149.154.167.91", port=443, static=True),
    DCOption(id=5, ip_address="149.154.171.5", port=443, static=True),
)


def dc_options_from_env(environ: Mapping[str, str] | None = None) -> tuple[DCOption, ...]:
    """Read local test-DC overrides from environment-style mappings.

    Args:
        environ: Mapping to read instead of :data:`os.environ`, defaulting to the process environment.

    Returns:
        Static options for populated ``MINIPROTO_TEST_DC1`` through ``MINIPROTO_TEST_DC5`` entries.

    Raises:
        ValueError: If an override is not a valid ``host:port`` or ``[ipv6]:port`` endpoint.
    """
    source = os.environ if environ is None else environ
    options: list[DCOption] = []
    for dc_id in range(1, 6):
        value = source.get(f"MINIPROTO_TEST_DC{dc_id}")
        if not value:
            continue
        host, port = _parse_endpoint(value, field=f"MINIPROTO_TEST_DC{dc_id}")
        options.append(DCOption(id=dc_id, ip_address=host, port=port, ipv6=":" in host, static=True))
    return tuple(options)


def default_dc_options(*, test_mode: bool) -> tuple[DCOption, ...]:
    """Return local test overrides or built-in DC endpoints.

    Args:
        test_mode: Whether the client will connect to Telegram's test environment.

    Returns:
        Production endpoints, or test overrides from ``MINIPROTO_TEST_DC1`` through ``MINIPROTO_TEST_DC5``. Test mode without overrides uses local ``test-dc-N.telegram.local`` placeholders, which require local DNS or a custom connector.
    """
    if test_mode:
        env_options = dc_options_from_env()
        return env_options or TEST_DC_OPTIONS
    return PRODUCTION_DC_OPTIONS


def dc_options_from_raw(raw_options: Iterable[RawDCOption]) -> tuple[DCOption, ...]:
    """Convert raw Telegram DC options to immutable session-model options.

    Args:
        raw_options: Decoded Telegram configuration options.

    Returns:
        Equivalent session options with optional raw flags normalized to booleans.
    """
    options: list[DCOption] = []
    for raw in raw_options:
        options.append(
            DCOption(
                id=int(raw.id),
                ip_address=str(raw.ip_address),
                port=int(raw.port),
                ipv6=bool(getattr(raw, "ipv6", False)),
                media_only=bool(getattr(raw, "media_only", False)),
                cdn=bool(getattr(raw, "cdn", False)),
                tcpo_only=bool(getattr(raw, "tcpo_only", False)),
                static=bool(getattr(raw, "static", False)),
                secret=getattr(raw, "secret", None),
                this_port_only=bool(getattr(raw, "this_port_only", False)),
            )
        )
    return tuple(options)


def select_dc_option(
    options: Iterable[DCOption],
    dc_id: int,
    *,
    prefer_ipv6: bool = False,
    prefer_static: bool = False,
    allow_media_only: bool = False,
    require_cdn: bool = False,
    transport: TransportConfig | None = None,
) -> DCOption:
    """Choose the best endpoint for a data center.

    Args:
        options: Candidate connection options.
        dc_id: Required Telegram data-center identifier.
        prefer_ipv6: Prefer an IPv6 candidate when one is available.
        prefer_static: Favor static DC addresses when connecting through a proxy.
        allow_media_only: Prefer dedicated media endpoints, falling back to regular ones.
        require_cdn: Restrict candidates to endpoints explicitly marked as CDN servers.
        transport: Optional connection policy for obfuscated-only endpoints, proxy addresses and web port restrictions.

    Returns:
        The best eligible endpoint, prioritizing the requested role before IP family.

    Raises:
        ValueError: If no endpoint matches ``dc_id`` and the optional CDN requirement.
    """
    allow_tcpo = transport is not None and transport.protocol == "tcp" and transport.obfuscated
    if transport is not None and transport.proxy is not None:
        prefer_static = True
        allow_tcpo &= not transport.proxy.lower().startswith("mtproxy://")
    web_ip = transport is not None and transport.protocol in {"http", "ws"}
    best = None
    best_score = -1
    for option in options:
        if (
            option.id != dc_id
            or (option.tcpo_only and not allow_tcpo)
            or (web_ip and option.this_port_only and option.port != 80)
            or option.cdn != require_cdn
            or (option.media_only and not allow_media_only)
        ):
            continue
        score = (
            8 * int(option.media_only == allow_media_only)
            + 4 * int(not prefer_ipv6 or option.ipv6)
            + 2 * int(not prefer_static or option.static)
            + int(option.ipv6 == prefer_ipv6)
        )
        if score == 15:
            return option
        if score > best_score:
            best, best_score = option, score
    if best is not None:
        return best
    kind = "CDN DC option" if require_cdn else "DC option"
    raise ValueError(f"no {kind} for dc_id={dc_id}")


def _parse_endpoint(value: str, *, field: str) -> tuple[str, int]:
    """Parse a configured hostname/port endpoint, including bracketed IPv6 literals.

    Args:
        value: Raw ``host:port`` or ``[ipv6]:port`` configuration value.
        field: Environment/configuration field name included in validation errors.
    """
    if value.startswith("["):
        host, separator, rest = value[1:].partition("]:")
        if separator != "]:":
            raise ValueError(f"{field} must use host:port or [ipv6]:port")
        port_text = rest
    else:
        host, separator, port_text = value.rpartition(":")
        if not separator:
            raise ValueError(f"{field} must use host:port")
    if not host:
        raise ValueError(f"{field} host must not be empty")
    try:
        port = int(port_text)
    except ValueError as exc:
        raise ValueError(f"{field} port must be an integer") from exc
    if not 0 < port < 65536:
        raise ValueError(f"{field} port must be between 1 and 65535")
    return host, port

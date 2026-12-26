"""Immutable configuration models for client connections, updates and media transfers."""

from __future__ import annotations

import math
import os
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Literal

from miniproto.session.storage import SessionStorage

if TYPE_CHECKING:
    from miniproto.media.scheduler import MediaBudget

TransportMode = Literal["tcp_abridged", "tcp_intermediate", "tcp_padded_intermediate", "tcp_full"]
TransportProtocol = Literal["tcp", "http", "https", "ws", "wss"]
UpdateQueueOverflowPolicy = Literal["raise", "drop_oldest", "drop_newest", "wait"]
_MEDIA_SCHEDULER_MIN_BYTES = 64 * 1024


def _check_integer(name: str, value: int, minimum: int) -> None:
    """Validate an integer resource limit.

    Args:
        name: Configuration field used in validation errors.
        value: Supplied limit.
        minimum: Smallest valid value, inclusive.
    """
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer of at least {minimum}")


def _check_duration(name: str, value: float, *, allow_zero: bool = False) -> None:
    """Validate a finite timeout or backoff duration.

    Args:
        name: Configuration field used in validation errors.
        value: Supplied duration in seconds.
        allow_zero: Whether a zero-length duration is valid.
    """
    if (
        isinstance(value, bool)
        or not isinstance(value, int | float)
        or not math.isfinite(value)
        or value < 0
        or (value == 0 and not allow_zero)
    ):
        raise ValueError(f"{name} must be a finite {'nonnegative' if allow_zero else 'positive'} duration")


@dataclass(slots=True, frozen=True)
class TransportConfig:
    """Connection transport settings with validated timeouts and payload limits.

    Attributes:
        mode: TCP framing mode, defaulting to ``"tcp_abridged"``.
        connect_timeout: Maximum seconds allowed to establish a connection.
        read_timeout: Maximum seconds allowed for a transport read.
        write_timeout: Maximum seconds allowed for a transport write.
        reconnect_backoff_initial: Initial reconnect delay in seconds.
        reconnect_backoff_max: Maximum reconnect delay in seconds.
        max_payload_size: Transport payload limit in bytes, also used to bound decompression of RPC results and pushed updates.
        proxy: Optional SOCKS5, HTTP(S) CONNECT or MTProxy URL, hidden from representations.
        protocol: Telegram transport, defaulting to TCP. HTTP(S) and WS(S) require the ``web`` extra. HTTP(S) uses HTTP message boundaries and ignores ``mode``.
        obfuscated: Use Telegram transport obfuscation over TCP. WebSocket connections and MTProxy always use it. It adds no authentication and does not replace MTProto encryption.
        compress_requests: Apply gzip to eligible text and batched API queries when the complete wire representation saves at least ten percent. Binary upload parts and authentication methods are excluded.
    """

    mode: TransportMode = "tcp_abridged"
    connect_timeout: float = 10.0
    read_timeout: float = 30.0
    write_timeout: float = 30.0
    reconnect_backoff_initial: float = 0.25
    reconnect_backoff_max: float = 5.0
    max_payload_size: int = 16 * 1024 * 1024
    proxy: str | None = field(default=None, repr=False)
    protocol: TransportProtocol = "tcp"
    obfuscated: bool = False
    compress_requests: bool = True

    def __post_init__(self) -> None:
        """Validate positive timeouts and payload size plus ordered reconnect bounds.

        Raises:
            ValueError: If a timeout or payload limit is non-positive, the initial reconnect delay is negative or the maximum delay is smaller than the initial delay.
        """
        if self.mode not in {"tcp_abridged", "tcp_intermediate", "tcp_padded_intermediate", "tcp_full"}:
            raise ValueError(f"unsupported transport mode {self.mode!r}")
        if self.protocol not in {"tcp", "http", "https", "ws", "wss"}:
            raise ValueError(f"unsupported transport protocol {self.protocol!r}")
        if not isinstance(self.obfuscated, bool):
            raise TypeError("obfuscated must be a bool")
        if not isinstance(self.compress_requests, bool):
            raise TypeError("compress_requests must be a bool")
        mtproxy = self.proxy is not None and self.proxy.lower().startswith("mtproxy://")
        if mtproxy and self.protocol != "tcp":
            raise ValueError("MTProxy requires a TCP connection")
        if self.obfuscated and self.protocol in {"http", "https"}:
            raise ValueError("HTTP transports do not use MTProto framing or obfuscation")
        if self.mode == "tcp_full" and (self.obfuscated or mtproxy or self.protocol in {"ws", "wss"}):
            raise ValueError("obfuscation requires abridged, intermediate or padded intermediate framing")
        for name in ("connect_timeout", "read_timeout", "write_timeout"):
            _check_duration(name, getattr(self, name))
        for name in ("reconnect_backoff_initial", "reconnect_backoff_max"):
            _check_duration(name, getattr(self, name), allow_zero=True)
        if self.reconnect_backoff_max < self.reconnect_backoff_initial:
            raise ValueError("reconnect_backoff_max must be greater than or equal to reconnect_backoff_initial")
        _check_integer("max_payload_size", self.max_payload_size, 1)


@dataclass(slots=True, frozen=True)
class DeviceInfo:
    """Application and device identity sent when initializing a Telegram session.

    Defaults identify this library without probing the host system. Supply platform-specific values to customize the metadata sent to Telegram.

    Attributes:
        device_model: Human-readable device model sent in Telegram initialization, defaulting to ``"miniproto"``.
        system_version: Operating-system version label sent to Telegram, defaulting to ``"unknown"``.
        app_version: Application version label sent to Telegram, defaulting to ``"0.3.0"``.
        lang_code: Preferred interface language code, defaulting to ``"en"``.
        system_lang_code: Device system language code, defaulting to ``"en"``.
    """

    device_model: str = "miniproto"
    system_version: str = "unknown"
    app_version: str = "0.3.0"
    lang_code: str = "en"
    system_lang_code: str = "en"


@dataclass(slots=True, frozen=True)
class ClientConfig:
    """Immutable client configuration for authentication, session storage, RPCs, updates and media.

    Args:
        api_id: Positive Telegram application identifier.
        api_hash: Telegram application secret, excluded from representations.
        session_storage: Optional session backend. When omitted, client construction requires ``MINIPROTO_SESSION_KEY`` and uses encrypted SQLite storage at ``session_path``.
        session_path: Path for the default encrypted SQLite session, defaulting to ``"miniproto.session.sqlite"``.
        transport: TCP transport configuration.
        device: Telegram-facing device metadata.
        update_queue_size: Capacity of each independent raw and public update queue, defaulting to 1000.
        update_queue_overflow: Action when either queue fills: ``"drop_oldest"`` (default), ``"drop_newest"``, ``"raise"`` or ``"wait"``.
        update_duplicate_window: Number of recent updates retained for duplicate suppression.
        dc_id: Initial Telegram datacenter identifier, defaulting to 2.
        test_mode: Select Telegram's test environment when true.
        auto_refresh_dc_options: Automatically refresh server routes at startup, expiry, a configuration update or a route miss. The default manages Telegram bootstrap and imported routes, leaving custom endpoint lists pinned. Set explicitly to override discovery.
        perfect_forward_secrecy: Bind a separate RAM-only temporary key on every non-CDN session. Telegram's parallel main session setting also enables this automatically.
        temporary_key_lifetime: Requested lifetime in seconds for each bound key, defaulting to one day.
        request_timeout: Default per-request timeout in seconds.
        max_request_retries: Retry budget shared by transient failures, raw file-reference renewal and automatic flood-wait sleeps. Datacenter migration has a separate limit of at least one retry.
        max_reconnect_attempts: Optional cap for transport reconnections.
        max_pending_rpcs: Maximum concurrently pending RPCs per sender. An additional request immediately raises PendingRpcLimitExceeded.
        flood_sleep_threshold: Maximum flood-wait duration in seconds to sleep automatically. ``None`` disables sleeping, ``0`` surfaces positive waits without sleeping.
        method_flood_cache_size: Number of method flood-wait entries to remember.
        media_concurrency: Optional default concurrent media requests.
        media_crypto_workers: Maximum large media envelope operations submitted concurrently to the event loop's executor. By default use up to four workers for multi-lane native transfers on multicore hosts. Zero keeps the codec inline.
        media_budget: Optional shared in-flight media budget across clients, DCs, directions and auxiliary sessions on one event loop. This complements per-DC caps and excludes result buffers, caches and disk I/O.
        media_max_buffer_size: Optional media buffering cap in bytes.
        media_download_max_in_flight_bytes_per_dc: Per-DC download scheduler byte budget.
        media_upload_max_in_flight_bytes_per_dc: Per-DC upload scheduler byte budget.
        media_download_small_queue_limit: Optional small-download queue limit.
        media_download_large_queue_limit: Optional large-download queue limit.
        media_idle_close: Seconds before unused media lanes close, ``None`` keeps them open for the client lifetime.
        bot_token: Optional bot token, excluded from representations.

    Raises:
        ValueError: If required identifiers or secrets are empty, limits are invalid or a media scheduler budget is below 64 KiB.

    Security:
        ``api_hash``, ``bot_token`` and the supplied storage backend are hidden from the dataclass representation, but callers remain responsible for protecting configuration values and session storage.
    """

    api_id: int
    api_hash: str = field(repr=False)
    session_storage: SessionStorage | None = field(default=None, repr=False)
    session_path: str | os.PathLike[str] = "miniproto.session.sqlite"
    transport: TransportConfig = field(default_factory=TransportConfig)
    device: DeviceInfo = field(default_factory=DeviceInfo)
    update_queue_size: int = 1000
    update_queue_overflow: UpdateQueueOverflowPolicy = "drop_oldest"
    update_duplicate_window: int = 2048
    dc_id: int = 2
    test_mode: bool = False
    request_timeout: float = 30.0
    max_request_retries: int = 2
    max_reconnect_attempts: int | None = None
    max_pending_rpcs: int = 512
    flood_sleep_threshold: int | None = None
    method_flood_cache_size: int = 512
    media_concurrency: int | None = None
    media_max_buffer_size: int | None = None
    media_download_max_in_flight_bytes_per_dc: int = 16 * 1024 * 1024
    media_upload_max_in_flight_bytes_per_dc: int = 8 * 1024 * 1024
    media_download_small_queue_limit: int | None = None
    media_download_large_queue_limit: int | None = None
    # Close idle lane senders after this delay, None keeps them open until client disconnect
    media_idle_close: float | None = 120.0
    bot_token: str | None = field(default=None, repr=False)
    media_crypto_workers: int | None = None
    auto_refresh_dc_options: bool | None = None
    perfect_forward_secrecy: bool = False
    temporary_key_lifetime: int = 86_400
    media_budget: MediaBudget | None = None

    def __post_init__(self) -> None:
        """Validate client, update, RPC and media resource limits.

        Raises:
            ValueError: If an identifier, timeout, queue size, retry count or configured resource bound violates its documented constraint.
        """
        for name in (
            "api_id",
            "dc_id",
            "update_queue_size",
            "update_duplicate_window",
            "max_pending_rpcs",
            "method_flood_cache_size",
        ):
            _check_integer(name, getattr(self, name), 1)
        for name in (
            "max_reconnect_attempts",
            "media_concurrency",
            "media_max_buffer_size",
            "media_download_small_queue_limit",
            "media_download_large_queue_limit",
        ):
            value = getattr(self, name)
            if value is not None:
                _check_integer(name, value, 1)
        _check_integer("max_request_retries", self.max_request_retries, 0)
        if self.auto_refresh_dc_options is not None and not isinstance(self.auto_refresh_dc_options, bool):
            raise ValueError("auto_refresh_dc_options must be a bool or None")
        if not isinstance(self.perfect_forward_secrecy, bool):
            raise ValueError("perfect_forward_secrecy must be a bool")
        _check_integer("temporary_key_lifetime", self.temporary_key_lifetime, 1)
        if self.temporary_key_lifetime >= 1 << 31:
            raise ValueError("temporary_key_lifetime must fit signed int32")
        if self.media_budget is not None:
            from miniproto.media.scheduler import MediaBudget

            if not isinstance(self.media_budget, MediaBudget):
                raise TypeError("media_budget must be a MediaBudget or None")
        if self.media_crypto_workers is not None:
            _check_integer("media_crypto_workers", self.media_crypto_workers, 0)
        if self.flood_sleep_threshold is not None:
            _check_integer("flood_sleep_threshold", self.flood_sleep_threshold, 0)
        for name in ("media_download_max_in_flight_bytes_per_dc", "media_upload_max_in_flight_bytes_per_dc"):
            _check_integer(name, getattr(self, name), _MEDIA_SCHEDULER_MIN_BYTES)
        _check_duration("request_timeout", self.request_timeout)
        if self.media_idle_close is not None:
            _check_duration("media_idle_close", self.media_idle_close)
        if not self.api_hash:
            raise ValueError("api_hash must not be empty")
        if self.update_queue_overflow not in {"raise", "drop_oldest", "drop_newest", "wait"}:
            raise ValueError("update_queue_overflow must be raise, drop_oldest, drop_newest or wait")
        if self.bot_token is not None and not self.bot_token:
            raise ValueError("bot_token must not be empty when set")

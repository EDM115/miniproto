"""Coordinate Telegram route refreshes across origin, media and CDN connections."""

from __future__ import annotations

import asyncio
import time
from collections import OrderedDict
from typing import TYPE_CHECKING

from miniproto.auth.dc import PRODUCTION_DC_OPTIONS, TEST_DC_OPTIONS, select_dc_option
from miniproto.auth.service import AuthService
from miniproto.errors import (
    AuthKeyNotFound,
    AuthKeyRegenerationRequired,
    FloodWait,
    InvalidDatacenter,
    RpcError,
    classify_rpc_error,
)
from miniproto.observability import record_metric
from miniproto.raw import functions, types
from miniproto.session.models import DCOption, SessionRecord

if TYPE_CHECKING:
    from miniproto.client import Client

_MISS_COOLDOWN = 30.0
_REFRESH_RETRY = 60.0


class _DcRoutes:
    """Own one shared refresh task and expiry timer for the connected account."""

    def __init__(self, client: Client) -> None:
        """Track one refresh request and one expiry timer per client

        Args:
            client: Client that owns the primary RPC sender and session storage.
        """
        self._client = client
        self._enabled = False
        self._timer: asyncio.TimerHandle | None = None
        self._task: asyncio.Task[tuple[DCOption, ...]] | None = None
        self._next_miss = 0.0
        self._refresh_app = False
        self._business: OrderedDict[str, types.BotBusinessConnection] = OrderedDict()
        self._lookups: dict[str, asyncio.Task[types.BotBusinessConnection]] = {}

    def reset_business(self) -> None:
        """Invalidate the previous login's business connections and outstanding lookups"""
        self._business.clear()
        for task in self._lookups.values():
            if task is not asyncio.current_task():
                task.cancel()
        self._lookups.clear()

    def remember_business(self, connection: object) -> None:
        """Keep routing, rights and disabled state from the latest committed bot update

        Args:
            connection: Connection descriptor from an update, scoped to this bot login.
        """
        if not isinstance(connection, types.BotBusinessConnection) or not connection.connection_id:
            return
        self._business[connection.connection_id] = connection
        self._business.move_to_end(connection.connection_id)
        if len(self._business) > 1024:
            self._business.popitem(last=False)

    def remember_lookup(self, connection_id: str, result: object) -> None:
        """Recover a missing descriptor from a lookup, preserving newer push updates

        Args:
            connection_id: Requested business connection identifier.
            result: Returned Updates envelope, which may contain a historical QTS value.
        """
        if connection_id in self._business:
            return
        updates = (result.update,) if isinstance(result, types.UpdateShort) else getattr(result, "updates", ())
        for update in reversed(updates):
            if isinstance(update, types.UpdateBotBusinessConnect) and update.connection.connection_id == connection_id:
                self.remember_business(update.connection)
                return

    async def business(self, connection_id: str) -> types.BotBusinessConnection:
        """Coalesce concurrent lookups and isolate cancellation of individual waiters

        Args:
            connection_id: Requested business connection identifier.
        """
        if not isinstance(connection_id, str) or not connection_id:
            raise ValueError("business connection ID must be a non-empty string")
        if not self._client.is_connected:
            raise ConnectionError("client must be connected before resolving business connections")
        cached = self._business.get(connection_id)
        if cached is not None:
            self._business.move_to_end(connection_id)
            return cached
        task = self._lookups.get(connection_id)
        if task is None:
            task = asyncio.create_task(self._fetch_business(connection_id), name="miniproto-business-connection")
            self._lookups[connection_id] = task

            def finish(done: asyncio.Task[types.BotBusinessConnection]) -> None:
                """Release a completed lookup, including when every waiter was cancelled

                Args:
                    done: Shared lookup that completed or failed.
                """
                if self._lookups.get(connection_id) is done:
                    self._lookups.pop(connection_id)
                if not done.cancelled():
                    done.exception()

            task.add_done_callback(finish)
        return await asyncio.shield(task)

    async def _fetch_business(self, connection_id: str) -> types.BotBusinessConnection:
        """Ask the home DC for a connection unknown to this login

        Args:
            connection_id: Requested business connection identifier.
        """
        client = self._client
        generation = client._session_generation
        updates = await client.invoke(functions.AccountGetBotBusinessConnection(connection_id=connection_id))
        if not client.is_connected or client._session_generation != generation:
            raise ConnectionError("login changed while resolving a business connection")
        self.remember_lookup(connection_id, updates)
        connection = self._business.get(connection_id)
        if connection is None:
            raise classify_rpc_error(RpcError("BUSINESS_CONNECTION_INVALID", code=400))
        return connection

    async def start(self) -> None:
        """Refresh expired Telegram-managed routes once a usable authorization key exists"""
        client = self._client
        if client.config.auto_refresh_dc_options is False or self._enabled:
            return
        record = await client._session_without_peers()
        if record.auth_key is None or not record.dc_options:
            return
        if client.config.auto_refresh_dc_options is None and not _telegram_managed(record):
            return
        self._enabled = True
        expires = record.metadata.get("dc_options_expires_at")
        if isinstance(expires, int) and expires > time.time():
            self._schedule(expires - time.time())
            return
        try:
            await self.refresh()
        except (AuthKeyNotFound, AuthKeyRegenerationRequired):
            raise
        except (RpcError, OSError, ValueError):
            # Keep usable bootstrap routes during a transient outage, the timer will retry
            record_metric("client.dc_refresh_fallback", 1)

    async def close(self) -> None:
        """Stop the timer and settle any active refresh before closing storage or switching accounts"""
        self._enabled = False
        self._refresh_app = False
        self._next_miss = 0.0
        if self._timer is not None:
            self._timer.cancel()
            self._timer = None
        pending: list[asyncio.Task[object]] = [
            task for task in self._lookups.values() if task is not asyncio.current_task()
        ]
        self.reset_business()
        task, self._task = self._task, None
        if task is not None and task is not asyncio.current_task():
            task.cancel()
            pending.append(task)
        if pending:
            await asyncio.gather(*pending, return_exceptions=True)

    def notify(self, update: object) -> None:
        """Respond to config notifications without running network I/O on the update drainer

        Args:
            update: Telegram configuration change notification from the update stream.
        """
        if not self._enabled:
            return
        self._refresh_app |= isinstance(update, types.UpdateConfig)
        self._begin()

    async def option(self, record: SessionRecord, dc_id: int, *, media: bool = False, cdn: bool = False) -> DCOption:
        """Try stored routes first, coalescing unknown-DC lookups and bounding repeated misses

        Args:
            record: Loaded session containing the account identity, connection options and metadata.
            dc_id: Logical Telegram data center identifier.
            media: Whether to prefer an endpoint reserved for file traffic.
            cdn: Whether to require a separate CDN endpoint.
        """

        def select(current: SessionRecord) -> DCOption:
            """Apply the same endpoint preferences before and after a configuration refresh

            Args:
                current: Current data-center options and IPv6 policy.
            """
            return select_dc_option(
                current.dc_options,
                dc_id,
                allow_media_only=media,
                require_cdn=cdn,
                prefer_ipv6=bool(current.metadata.get("force_try_ipv6")),
                transport=self._client.config.transport,
            )

        try:
            return select(record)
        except ValueError:
            if not self._enabled or self._task is asyncio.current_task():
                raise
            now = asyncio.get_running_loop().time()
            if now < self._next_miss and self._task is None:
                # The caller may have captured its snapshot just before another request refreshed it
                return select(await self._client._session_without_peers())
            self._next_miss = now + _MISS_COOLDOWN
        await self.refresh()
        return select(await self._client._session_without_peers())

    async def refresh(self) -> tuple[DCOption, ...]:
        """Join a shared refresh without giving a cancelled waiter ownership of other callers' work"""
        if not self._client.is_connected:
            raise ConnectionError("client must be connected before refreshing routes")
        return await asyncio.shield(self._begin())

    def _begin(self) -> asyncio.Task[tuple[DCOption, ...]]:
        """Start a configuration fetch or return the one already in progress"""
        task = self._task
        if task is None or task.done():
            task = asyncio.create_task(self._fetch(), name="miniproto-dc-options")
            task.add_done_callback(self._finished)
            self._task = task
        return task

    def _finished(self, task: asyncio.Task[tuple[DCOption, ...]]) -> None:
        """Observe failures and retry after the longer of the server wait or the refresh interval

        Args:
            task: Shared route refresh task whose result or exception is now available.
        """
        if self._task is task:
            self._task = None
        if not task.cancelled() and (error := task.exception()) is not None:
            record_metric("client.dc_refresh_errors", 1, attributes={"error_type": type(error).__name__})
            delay = max(_REFRESH_RETRY, error.seconds) if isinstance(error, FloodWait) else _REFRESH_RETRY
            self._schedule(delay)

    def _schedule(self, delay: float) -> None:
        """Schedule a refresh while server-managed routing is enabled

        Args:
            delay: Seconds until the next refresh.
        """
        if self._enabled:
            if self._timer is not None:
                self._timer.cancel()
            self._timer = asyncio.get_running_loop().call_later(max(1.0, delay), self._begin)

    async def _fetch(self) -> tuple[DCOption, ...]:
        """Fetch and persist routes through the primary connection without recursively migrating it"""
        client = self._client
        # A miss during migration can already own the migration lock
        result = await client._invoke_via_sender(
            functions.HelpGetConfig(),
            ensure_sender=client._ensure_sender,
            drop_sender=client._drop_sender,
            request_timeout=None,
            flood_sleep_threshold=None,
            retry=True,
            migrate_session=False,
        )
        if not isinstance(result, types.Config):
            raise InvalidDatacenter("help.getConfig returned an unexpected response")
        options = await AuthService(client.config, client._storage, client.invoke).persist_dc_options(result)
        if (result.tmp_sessions or 0) > 1:
            client._require_temporary_keys = True
        self._schedule(result.expires - result.date if result.expires > result.date else _REFRESH_RETRY)
        record_metric("client.dc_refresh", 1, attributes={"routes": len(options)})
        if self._refresh_app:
            self._refresh_app = False
            await client._upload_limit_parts_from_app_config(refresh=True)
        return options


def _telegram_managed(record: SessionRecord) -> bool:
    """Respect explicit private endpoints unless the caller opted into server-managed routing

    Args:
        record: Loaded session containing the account identity, connection options and metadata.
    """
    return (
        "dc_options_expires_at" in record.metadata
        or "session_import_format" in record.metadata
        or record.dc_options == PRODUCTION_DC_OPTIONS
        or record.dc_options == TEST_DC_OPTIONS
    )

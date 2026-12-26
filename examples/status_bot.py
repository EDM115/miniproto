"""Answer a private /status command using a local health report. Run --demo to try it offline."""

from __future__ import annotations

import argparse
import asyncio
import json
import logging
import os
import re
from contextlib import suppress
from datetime import UTC, datetime, timedelta
from pathlib import Path

from miniproto import Client, ClientConfig, FloodWait, NewMessage, RpcError, event_loop
from miniproto.raw import types

MAX_BYTES = 16_384


def format_report(data: bytes, now: datetime) -> str:
    """Expose only the service name, known state and age, never the underlying diagnostic text."""
    if len(data) > MAX_BYTES:
        raise ValueError("Report too large")
    report = json.loads(data)
    if not isinstance(report, dict):
        raise ValueError("Expected a JSON object")
    service = report.get("service")
    state = report.get("state")
    timestamp = report.get("checked_at")
    if not isinstance(service, str) or not re.fullmatch(r"[a-zA-Z0-9 _-]{1,48}", service):
        raise ValueError("Invalid service name")
    if state not in ("healthy", "degraded", "down") or not isinstance(timestamp, str):
        raise ValueError("Invalid status")
    checked = datetime.fromisoformat(timestamp)
    if checked.tzinfo is None or checked > now:
        raise ValueError("Expected a past timestamp with a time zone")
    age = now - checked
    freshness = "stale" if age >= timedelta(minutes=5) else "current"
    return f"{service} · {state}\nLast check {int(age.total_seconds())}s ago ({freshness})"


def read_report(path: Path) -> str:
    """A monitoring job can atomically replace this small file after each health check."""
    try:
        with path.open("rb") as stream:
            return format_report(stream.read(MAX_BYTES + 1), datetime.now(UTC))
    except (OSError, ValueError, RecursionError):
        return "Status unavailable. Check the monitoring job."


async def handle(client: Client, event: NewMessage, owner: int, report: Path) -> None:
    """Only reply to a direct, incoming command from the configured operator."""
    msg = event.message
    if msg is None or msg.peer.kind != "user" or msg.peer.id != owner or msg.text.strip() != "/status":
        return
    raw = msg.raw
    if (
        not isinstance(raw, types.Message | types.UpdateShortMessage)
        or raw.out
        or raw.fwd_from is not None
        or raw.via_bot_id is not None
    ):
        return
    if isinstance(raw, types.Message) and raw.from_id is not None and raw.from_id != types.PeerUser(user_id=owner):
        return
    text = await asyncio.to_thread(read_report, report)
    await client.send_message(msg.peer, text, no_webpage=True)


async def serve(owner: int, report: Path, session: Path) -> None:
    token = os.environ["MINIPROTO_BOT_TOKEN"]
    bot_id = int(token.partition(":")[0])
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]), api_hash=os.environ["MINIPROTO_API_HASH"], session_path=session
    )
    client = Client(config)
    ready = asyncio.Event()

    @client.on(NewMessage)
    async def receive(event: NewMessage) -> None:
        await ready.wait()
        try:
            await handle(client, event, owner, report)
        except FloodWait as wait:
            logging.warning("No reply. Telegram asked for a pause of %s seconds.", wait.seconds)
        except RpcError as exc:
            logging.warning("Status request failed (%s).", type(exc).__name__)

    async with client:
        if not await client.is_authorized():
            await client.sign_in_bot(token)
        me = await client.get_me(refresh=True)
        if not me.is_bot or me.id != bot_id:
            raise SystemExit("Choose a separate session file for this bot")
        ready.set()
        print("Ready for /status in the operator's private chat.", flush=True)
        await client.wait_for_updates()


def demo() -> None:
    now = datetime(2026, 8, 24, 10, 30, tzinfo=UTC)
    for seconds in (18, 600):
        payload = {
            "service": "Build queue",
            "state": "healthy",
            "checked_at": (now - timedelta(seconds=seconds)).isoformat(),
        }
        print(format_report(json.dumps(payload).encode(), now))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--demo", action="store_true", help="show current and stale reports offline")
    mode.add_argument("--serve", type=Path, metavar="REPORT", help="read a JSON report when the operator asks")
    parser.add_argument("--owner", type=int, help="numeric Telegram ID of the operator")
    parser.add_argument("--session", type=Path, help="dedicated encrypted bot session file")
    args = parser.parse_args()
    if args.demo:
        demo()
    elif args.owner is None or not 0 < args.owner < 2**63 or not args.session:
        parser.error("--serve requires --owner and --session")
    elif not args.serve.is_file() or args.session.resolve() == args.serve.resolve():
        parser.error("Choose an existing report file and a separate session path")
    else:
        with suppress(KeyboardInterrupt):
            event_loop.run(serve(args.owner, args.serve, args.session))

"""Exercise the standalone examples with local messages, sessions and outgoing requests."""

from __future__ import annotations

import asyncio
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from pathlib import Path
from unittest.mock import AsyncMock

import pytest
from examples import release_notifier, saved_links, status_bot

from miniproto import Client, Message, NewMessage, Peer
from miniproto.messages import message_from_raw
from miniproto.raw import functions, types


def test_bookmarks_preserve_utf16_boundaries_and_use_the_newest_copy() -> None:
    async def run() -> None:
        items = [item async for item in saved_links.bookmarks(saved_links.sample())]
        assert [(row["message_id"], row["url"]) for row in items] == [
            (42, "https://example.org/recipes#bread"),
            (38, "https://example.org/watch?id=8"),
        ]
        for item in items:
            assert datetime.fromisoformat(str(item["saved_at"])).tzinfo == UTC

    asyncio.run(run())


def test_bookmarks_skip_invalid_spans_and_non_web_links() -> None:
    url = "https://example.org/x"
    raw = types.Message(
        id=1,
        date=100,
        peer_id=types.PeerUser(user_id=21),
        message="🥖 " + url,
        entities=(
            types.MessageEntityUrl(offset=1, length=2),
            types.MessageEntityUrl(offset=3, length=len(url) + 1),
            types.MessageEntityTextUrl(offset=0, length=2, url="tg://resolve?domain=test"),
            types.MessageEntityTextUrl(offset=0, length=2, url="https://[broken"),
            types.MessageEntityTextUrl(offset=0, length=2, url="https://operator:password@example.org"),
            types.MessageEntityUrl(offset=3, length=len(url)),
        ),
    )
    message = message_from_raw(types.Message.deserialize(raw.serialize()), fallback_peer=Peer(id=21, kind="user"))
    assert list(saved_links.web_links(message)) == [url]


def test_release_retry_reuses_one_wire_id_per_channel_and_tag() -> None:
    requests: list[functions.MessagesSendMessage] = []

    async def send(peer: Peer, text: str, *, random_id: int, no_webpage: bool) -> Message:
        assert peer.access_hash is not None
        request = functions.MessagesSendMessage(
            peer=types.InputPeerChannel(channel_id=peer.id, access_hash=peer.access_hash),
            message=text,
            random_id=random_id,
            no_webpage=no_webpage,
        )
        requests.append(functions.MessagesSendMessage.deserialize(request.serialize()))
        return Message(id=123, peer=peer, text=text, date=datetime.now(UTC))

    async def run() -> None:
        client = AsyncMock(spec=Client)
        client.send_message.side_effect = send
        target = Peer(id=27, kind="channel", access_hash=37)
        for tag in ("release/2.0", "release/2.0", "release/2.1"):
            await release_notifier.publish(client, target, "example/project", tag)
        await release_notifier.publish(client, replace(target, id=28), "example/project", "release/2.0")
        with pytest.raises(ValueError):
            await release_notifier.publish(client, Peer(id=27, kind="user"), "example/project", "v1")
        assert client.send_message.await_count == 4

    asyncio.run(run())
    assert requests[0].random_id == requests[1].random_id
    assert len({call.random_id for call in requests}) == 3
    assert requests[0].no_webpage
    assert requests[0].message.endswith("/releases/tag/release%2F2.0")
    for repo, tag in (("elsewhere", "v1"), ("owner/name", "../a\nspoof"), ("owner/name", "..")):
        with pytest.raises(ValueError):
            release_notifier.announcement(repo, tag)


def test_status_bot_restricts_access_before_opening_the_report(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / "current.json"
    reads = []

    def read_report(path: Path) -> str:
        reads.append(path)
        return "healthy"

    monkeypatch.setattr(status_bot, "read_report", read_report)

    async def run() -> None:
        client = AsyncMock(spec=Client)
        owner = Peer(id=21, kind="user")
        sender = types.PeerUser(user_id=21)

        def command_message(
            *,
            from_id: types.PeerUser | None = None,
            out: bool = False,
            via_bot_id: int | None = None,
            fwd_from: types.MessageFwdHeader | None = None,
        ) -> types.Message:
            return types.Message(
                id=7,
                date=100,
                peer_id=sender,
                message="/status",
                from_id=from_id,
                out=out,
                via_bot_id=via_bot_id,
                fwd_from=fwd_from,
            )

        command = message_from_raw(command_message(), fallback_peer=owner)
        for msg in (
            None,
            replace(command, peer=replace(owner, id=22)),
            replace(command, peer=replace(owner, kind="chat")),
            replace(command, raw=command_message(from_id=types.PeerUser(user_id=22))),
            replace(command, raw=command_message(out=True)),
            replace(command, raw=command_message(via_bot_id=77)),
            replace(command, raw=command_message(fwd_from=types.MessageFwdHeader(date=100))),
            replace(command, text="/status /etc/passwd"),
        ):
            await status_bot.handle(client, NewMessage(message=msg), 21, path)
        assert not reads
        client.send_message.assert_not_awaited()
        await status_bot.handle(client, NewMessage(message=command), 21, path)
        client.send_message.assert_awaited_once_with(owner, "healthy", no_webpage=True)
        assert reads == [path]

    asyncio.run(run())


def test_health_report_age_redaction_and_invalid_input(tmp_path: Path) -> None:
    report = b'{"service":"Build queue","state":"healthy","checked_at":"2026-03-10T12:00:00+02:00","trace":"private details"}'
    checked = datetime(2026, 3, 10, 10, tzinfo=UTC)
    fresh = status_bot.format_report(report, checked + timedelta(seconds=299))
    stale = status_bot.format_report(report, checked + timedelta(minutes=5))
    assert "private details" not in fresh and "healthy" in fresh and "current" in fresh
    assert "stale" in stale and "300s" in stale
    with pytest.raises(ValueError):
        status_bot.format_report(report, checked - timedelta(seconds=1))
    path = tmp_path / "report.json"
    for content in [report + b" " * status_bot.MAX_BYTES, b'{"partial":', b"null", b"[]"]:
        path.write_bytes(content)
        assert "unavailable" in status_bot.read_report(path).lower()

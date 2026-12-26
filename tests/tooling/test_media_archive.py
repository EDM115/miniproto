"""Exercise the standalone archiver against local media replies and encrypted test sessions."""

from __future__ import annotations

import asyncio
import sqlite3
from collections.abc import AsyncGenerator
from contextlib import closing
from dataclasses import replace
from pathlib import Path

import pytest
from examples import media_archive
from examples.media_archive import ArchiveError, DemoSource, Summary, archive, filename, live, parse_args

from miniproto import (
    AuthKey,
    Client,
    EncryptedSQLiteSessionStorage,
    FloodWait,
    Media,
    MediaDownloadResult,
    Message,
    Peer,
    SessionRecord,
    UserIdentity,
)
from miniproto.raw import types

SAVED = Peer(id=1, kind="self")


def test_archive_retries_short_replies_and_repairs_same_length_corruption(tmp_path: Path) -> None:
    folder = tmp_path / "archive"
    first = asyncio.run(archive(DemoSource(interrupt=True), folder, 1, SAVED))
    assert first == Summary(scanned=4, saved=1, reused=1, skipped=1, failed=1, written=12)
    (complete,) = (folder / "files").iterdir()
    assert complete.read_bytes() == b"Train times\n"
    assert not (tmp_path / "itinerary.txt").exists()

    restarted = asyncio.run(archive(DemoSource(), folder, 1, SAVED))
    assert restarted == Summary(scanned=4, saved=1, reused=2, skipped=1, written=14)
    with closing(sqlite3.connect(folder / "archive.sqlite")) as db:
        rows = dict(db.execute("SELECT id, name FROM messages"))
    assert set(rows) == {2, 3, 4}  # The protected fourth occurrence has no receipt
    assert rows[2] == rows[4] == complete.name
    assert (folder / "files" / rows[3]).read_bytes() == b"Boarding pass\n"

    complete.write_bytes(b"?" * 12)
    repaired = asyncio.run(archive(DemoSource(), folder, 1, SAVED))
    assert repaired == Summary(scanned=4, saved=1, reused=2, skipped=1, written=12)
    assert complete.read_bytes() == b"Train times\n"
    assert asyncio.run(archive(DemoSource(), folder, 1, SAVED)).saved == 0


def test_resume_preserves_the_original_window_and_checks_its_owner(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(media_archive, "BATCH_SIZE", 1)
    first = asyncio.run(archive(DemoSource(interrupt=True), tmp_path, 1, SAVED, limit=3))
    assert (first.scanned, first.saved, first.failed) == (2, 1, 1)
    for owner, peer in ((2, SAVED), (1, Peer(id=1, kind="channel")), (1, Peer(id=2, kind="self"))):
        with pytest.raises(ArchiveError):
            asyncio.run(archive(DemoSource(), tmp_path, owner, peer))

    seen = []

    class NewHistory(DemoSource):
        async def iter_history(self, peer: Peer, *, offset_id: int, limit: int) -> AsyncGenerator[Message]:
            async for message in super().iter_history(peer, offset_id=offset_id, limit=limit):
                if not offset_id and message.id == 4:
                    seen.append(5)
                    yield replace(message, id=5)
                seen.append(message.id)
                yield message

    resumed = asyncio.run(archive(NewHistory(), tmp_path, 1, SAVED))
    assert seen == [3, 2]
    assert (resumed.saved, resumed.reused) == (1, 1)
    asyncio.run(archive(NewHistory(), tmp_path, 1, SAVED, limit=1))
    assert seen == [3, 2, 5]


def test_flood_wait_cancels_the_other_download_without_publishing_a_partial_file(tmp_path: Path) -> None:
    async def run() -> None:
        started = asyncio.Event()
        stopped = asyncio.Event()

        class LimitedSource(DemoSource):
            async def download_media(self, media: Media, destination: Path) -> MediaDownloadResult:
                if media.id == 8:
                    await started.wait()
                    raise FloodWait(47)
                await asyncio.to_thread(destination.write_bytes, b"partial")
                started.set()
                try:
                    await asyncio.Future()
                finally:
                    stopped.set()
                raise AssertionError("This download should be cancelled")

        async with asyncio.timeout(5):
            with pytest.raises(FloodWait) as failure:
                await archive(LimitedSource(), tmp_path, 1, SAVED, jobs=2)
        assert failure.value.seconds == 47 and stopped.is_set()

    asyncio.run(run())
    assert not list((tmp_path / "files").iterdir())
    assert {file.name for file in tmp_path.iterdir()} == {"files", "archive.sqlite"}
    recovered = asyncio.run(archive(DemoSource(), tmp_path, 1, SAVED))
    assert (recovered.saved, recovered.failed) == (2, 0)


def test_photo_variants_and_documents_have_distinct_safe_paths() -> None:
    def photo(variant: str, reference: bytes = b"first") -> types.InputPhotoFileLocation:
        return types.InputPhotoFileLocation(id=42, access_hash=123, file_reference=reference, thumb_size=variant)

    document = types.InputDocumentFileLocation(id=42, access_hash=123, file_reference=b"first", thumb_size="")
    media = Media(id=42, size=10, location=photo("x"), file_name="../../other.exe")
    names = {
        filename(media, 10),
        filename(replace(media, location=photo("y")), 10),
        filename(replace(media, location=document), 10),
    }
    assert len(names) == 3 and all(name and Path(name).name == name and not name.endswith(".exe") for name in names)
    assert filename(media, 10) == filename(replace(media, location=photo("x", b"renewed")), 10)
    assert filename(replace(media, protected=True), 10) is None
    assert filename(replace(media, size=None), 10) is None
    assert filename(media, 9) is None


def test_live_mode_rejects_missing_unsigned_and_bot_sessions_before_connecting(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def unexpected_connection(self: Client) -> None:
        pytest.fail("The archive must reject this session locally")

    monkeypatch.setattr(Client, "connect", unexpected_connection)
    monkeypatch.setenv("MINIPROTO_API_ID", "1")
    monkeypatch.setenv("MINIPROTO_API_HASH", "synthetic")
    monkeypatch.setenv("MINIPROTO_SESSION_KEY", "a" * 32)
    session = tmp_path / "user.sqlite"
    output = tmp_path / "archive"
    args = parse_args(["--chat", "me", "--session", str(session), "--output", str(output)])
    with pytest.raises(ArchiveError):
        asyncio.run(live(args))
    assert not session.exists()

    async def run() -> None:
        for user in (None, UserIdentity(id=55, is_bot=True)):
            storage = EncryptedSQLiteSessionStorage(session)
            await storage.save(SessionRecord(dc_id=2, auth_key=AuthKey(dc_id=2, key=b"a" * 256), user=user))
            await storage.close()
            with pytest.raises(ArchiveError):
                await live(args)

    asyncio.run(run())
    assert not output.exists()

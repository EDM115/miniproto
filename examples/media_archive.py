"""Archive photos and documents you have permission to keep from one Telegram chat.

    python examples/media_archive.py --demo
    python examples/media_archive.py --chat me --session .tmp/user.session.sqlite --output .tmp/archive

Live mode needs MINIPROTO_API_ID, MINIPROTO_API_HASH and MINIPROTO_SESSION_KEY in the environment and an existing encrypted miniproto user session.
Use a private directory for the plaintext files/ and archive.sqlite. Treat all files as untrusted.

Rerun the same command after an interruption. An unfinished scan resumes its original window.
Complete files are checked against local SHA-256 digests and partial files restart from zero.
The next fresh scan starts at the newest message. Deleting or editing a message won't remove earlier files.
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import os
import re
import sqlite3
import sys
import tempfile
from collections.abc import AsyncGenerator, Generator, Sequence
from contextlib import aclosing, closing, contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from miniproto import (
    BadRequest,
    Client,
    ClientConfig,
    EncryptedSQLiteSessionStorage,
    FloodWait,
    Forbidden,
    Media,
    MediaBudget,
    MediaDownloadResult,
    Message,
    NotFound,
    Peer,
    event_loop,
)
from miniproto.media import MediaDownloadError, download_media
from miniproto.messages import message_from_raw
from miniproto.raw import functions, types
from miniproto.session.models import session_record_from_mapping

MIB = 1024 * 1024
BATCH_SIZE = 32
EXTENSIONS = {
    "application/pdf": ".pdf",
    "audio/mpeg": ".mp3",
    "audio/ogg": ".ogg",
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "text/plain": ".txt",
    "video/mp4": ".mp4",
}


class ArchiveError(Exception):
    """An actionable diagnostic safe to show without printing request or session data."""


class Source(Protocol):
    """The two client operations the offline demonstration also implements."""

    def iter_history(self, peer: Peer, *, offset_id: int, limit: int) -> AsyncGenerator[Message]: ...

    async def download_media(self, media: Media, destination: Path) -> MediaDownloadResult: ...


@dataclass
class Summary:
    scanned: int = 0
    saved: int = 0
    reused: int = 0
    skipped: int = 0
    failed: int = 0
    written: int = 0

    def __str__(self) -> str:
        return f"{self.scanned} messages, {self.saved} saved ({self.written:,} bytes), {self.reused} reused, {self.skipped} skipped, {self.failed} failed"


@contextmanager
def manifest(folder: Path, account: int, peer: Peer) -> Generator[sqlite3.Connection]:
    """Keep a single writer and bind this archive to a stable account and conversation."""
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = folder / "archive.sqlite"
    files = folder / "files"
    if folder.is_symlink() or path.is_symlink() or files.is_symlink():
        raise ArchiveError("Use a private archive directory without symlinks.")
    fresh = not path.exists()
    if fresh:
        if any(folder.iterdir()):
            raise ArchiveError("Choose an empty directory for a new archive.")
        path.touch(mode=0o600, exist_ok=False)
    scope = account, peer.kind, peer.id
    with closing(sqlite3.connect(path, timeout=0)) as db:
        db.execute("PRAGMA locking_mode = EXCLUSIVE")
        db.execute("PRAGMA foreign_keys = ON")
        with db:
            db.execute("BEGIN EXCLUSIVE")
            if fresh:
                db.execute(
                    "CREATE TABLE source (account INTEGER, kind TEXT, peer INTEGER, offset_id INTEGER, remaining INTEGER)"
                )
                db.execute("INSERT INTO source VALUES (?, ?, ?, 0, 0)", scope)
                db.execute("CREATE TABLE files (name TEXT PRIMARY KEY, sha256 TEXT NOT NULL)")
                db.execute("CREATE TABLE messages (id INTEGER PRIMARY KEY, name TEXT NOT NULL REFERENCES files(name))")
            elif db.execute("SELECT account, kind, peer FROM source LIMIT 2").fetchall() != [scope]:
                raise ArchiveError("This archive belongs to another account or chat. Choose a separate directory.")
        files.mkdir(mode=0o700, exist_ok=True)
        yield db


def filename(media: Media, max_bytes: int) -> str | None:
    """Never use a sender's filename, an access hash or an expiring reference as a path."""
    if not media.size or not 0 < media.size <= max_bytes:
        return None
    # This public check also covers message-level forwarding restrictions and expiry timers
    if media.file_id is None:
        return None
    location = media.location
    if isinstance(location, types.InputPhotoFileLocation) and 0 < len(location.thumb_size) <= 8:
        variant = location.thumb_size.encode().hex()
        return f"photo-{location.id}-{variant}-{media.size}.jpg"
    if isinstance(location, types.InputDocumentFileLocation) and not location.thumb_size:
        extension = EXTENSIONS.get(media.mime_type or "", ".bin")
        return f"document-{location.id}-{media.size}{extension}"
    return None


def checksum(path: Path, size: int) -> str | None:
    """Stream the file through a fixed-size buffer, including on restart."""
    if path.is_symlink() or not path.is_file() or path.stat().st_size != size:
        return None
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


async def staged_digest(path: Path, size: int) -> str | None:
    """Wait for the background reader to release the staging file before cancellation removes it."""
    reader = asyncio.create_task(asyncio.to_thread(checksum, path, size))
    try:
        return await asyncio.shield(reader)
    except asyncio.CancelledError:
        await asyncio.gather(reader, return_exceptions=True)
        raise


async def save_batch(
    source: Source,
    db: sqlite3.Connection,
    folder: Path,
    staging: Path,
    messages: list[Message],
    summary: Summary,
    jobs: int,
    max_bytes: int,
) -> None:
    """Group repeated attachments before scheduling work and keep each message's provenance."""
    groups: dict[str, tuple[Media, list[int]]] = {}
    for message in messages:
        media = message.media
        if media is None or (name := filename(media, max_bytes)) is None:
            summary.skipped += 1
            continue
        groups.setdefault(name, (media, []))[1].append(message.id)

    pending = iter(groups.items())

    async def worker() -> None:
        for name, (media, ids) in pending:
            assert media.size is not None
            target = folder / "files" / name
            row = db.execute("SELECT sha256 FROM files WHERE name = ?", (name,)).fetchone()
            if row is None or await asyncio.to_thread(checksum, target, media.size) != row[0]:
                temporary = staging / name
                try:
                    await source.download_media(media, temporary)
                    digest = await staged_digest(temporary, media.size)
                    if digest is None or (row is not None and digest != row[0]):
                        raise MediaDownloadError("Unexpected length or digest")
                except (MediaDownloadError, BadRequest, Forbidden, NotFound) as error:
                    print(f"Message {ids[0]} failed ({type(error).__name__}).", file=sys.stderr)
                    summary.failed += len(ids)
                    continue
                # Publish only verified files, then commit their receipts before yielding to the next task
                temporary.replace(target)
                db.execute("INSERT OR IGNORE INTO files VALUES (?, ?)", (name, digest))
                summary.saved += 1
                summary.written += media.size
                summary.reused += len(ids) - 1
            else:
                summary.reused += len(ids)
            with db:
                db.executemany(
                    "INSERT INTO messages VALUES (?, ?) ON CONFLICT(id) DO UPDATE SET name = excluded.name WHERE name != excluded.name",
                    ((message_id, name) for message_id in ids),
                )

    try:
        async with asyncio.TaskGroup() as group:
            for _ in range(min(jobs, len(groups))):
                group.create_task(worker())
    except ExceptionGroup as errors:
        # TaskGroup has already cancelled and joined the other workers
        waits = [error for error in errors.exceptions if isinstance(error, FloodWait)]
        if waits:
            raise max(waits, key=lambda error: error.seconds) from None
        raise errors.exceptions[0] from None


async def archive(
    source: Source, folder: Path, account: int, peer: Peer, *, limit: int = 100, jobs: int = 3, max_mib: int = 512
) -> Summary:
    """Advance the exclusive offset only once every eligible item in a batch is safe."""
    summary = Summary()
    with manifest(folder, account, peer) as db, tempfile.TemporaryDirectory(dir=folder) as staging:
        offset, remaining = db.execute("SELECT offset_id, remaining FROM source").fetchone()
        remaining = remaining or limit
        async with aclosing(source.iter_history(peer, offset_id=offset, limit=remaining)) as history:
            while remaining:
                messages = []
                for _ in range(min(BATCH_SIZE, remaining)):
                    message = await anext(history, None)
                    if message is None:
                        break
                    if (message.peer.kind, message.peer.id) != (peer.kind, peer.id):
                        raise ArchiveError("History returned a message from another chat.")
                    if not offset:
                        # Pin the first window before downloading, even if newer messages arrive during a restart
                        upper = message.id + 1 if message.id < 2**31 - 1 else 0
                        with db:
                            db.execute("UPDATE source SET offset_id = ?, remaining = ?", (upper, remaining))
                    offset = message.id
                    messages.append(message)
                if not messages:
                    break
                summary.scanned += len(messages)
                await save_batch(source, db, folder, Path(staging), messages, summary, jobs, max_mib * MIB)
                if summary.failed:
                    return summary
                remaining -= len(messages)
                with db:
                    db.execute(
                        "UPDATE source SET offset_id = ?, remaining = ?", (offset if remaining else 0, remaining)
                    )
            if remaining:
                with db:
                    db.execute("UPDATE source SET offset_id = 0, remaining = 0")
    return summary


class DemoSource:
    """Drive the real file downloader with local upload.getFile replies, including a short first reply."""

    def __init__(self, *, interrupt: bool = False) -> None:
        self.interrupt = interrupt
        self.documents = {7: b"Train times\n", 8: b"Boarding pass\n"}

    async def iter_history(self, peer: Peer, *, offset_id: int, limit: int) -> AsyncGenerator[Message]:
        for message_id, file_id in ((4, 7), (3, 8), (2, 7), (1, 8)):
            if (offset_id and message_id >= offset_id) or not limit:
                continue
            document = types.Document(
                id=file_id,
                access_hash=42,
                file_reference=b"demo",
                date=100,
                mime_type="text/plain",
                size=len(self.documents[file_id]),
                dc_id=2,
                attributes=(types.DocumentAttributeFilename(file_name="../../itinerary.txt"),),
            )
            raw = types.Message(
                id=message_id,
                date=100,
                peer_id=types.PeerUser(user_id=peer.id),
                message="",
                media=types.MessageMediaDocument(document=document),
                noforwards=message_id == 1,
            )
            yield message_from_raw(raw, fallback_peer=peer)
            limit -= 1

    async def download_media(self, media: Media, destination: Path) -> MediaDownloadResult:
        async def invoke(request: functions.UploadGetFile, **kwargs: object) -> types.UploadFile:
            payload = self.documents[request.location.id]
            if self.interrupt and request.location.id == 8:
                payload = b""
            part = payload[request.offset : request.offset + request.limit]
            return types.UploadFile(type=types.StorageFileUnknown(), mtime=100, bytes=part)

        return await download_media(invoke, media, destination)


async def demo() -> None:
    """Close and reopen the same temporary archive to demonstrate recovery."""
    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        peer = Peer(id=1, kind="self")
        print("Offline run with one deliberately truncated reply", flush=True)
        print(await archive(DemoSource(interrupt=True), folder, 1, peer))
        print("Restart with the same archive")
        print(await archive(DemoSource(), folder, 1, peer))


async def live(args: argparse.Namespace) -> Summary:
    """Reject missing, unsigned and bot sessions before connecting, then verify the active account."""
    if not args.session.is_file() or not args.session.stat().st_size:
        raise ArchiveError("Provide an existing encrypted user session with --session.")
    for variable in ("MINIPROTO_API_ID", "MINIPROTO_API_HASH", "MINIPROTO_SESSION_KEY"):
        if not os.environ.get(variable):
            raise ArchiveError(f"Set {variable} in the environment.")
    storage = EncryptedSQLiteSessionStorage(args.session)
    try:
        payload = await storage.load()
        record = session_record_from_mapping(payload) if payload else None
        if not record or not record.auth_key or not record.user or record.user.is_bot:
            raise ArchiveError("This example requires a signed-in user session.")
        account = record.user.id
        config = ClientConfig(
            api_id=int(os.environ["MINIPROTO_API_ID"]),
            api_hash=os.environ["MINIPROTO_API_HASH"],
            dc_id=record.auth_key.dc_id,
            session_storage=storage,
            flood_sleep_threshold=30,
            media_concurrency=3,
            media_max_buffer_size=2 * MIB,
            media_budget=MediaBudget(8 * MIB),
        )
        # Release the decoded peer cache before the client loads its own copy
        del record, payload
        async with Client(config) as client:
            me = await client.get_me(refresh=True)
            if me.is_bot or me.id != account:
                raise ArchiveError("Telegram returned a different account. Check the user session.")
            peer = await client.resolve_peer(args.chat)
            return await archive(
                client, args.output, me.id, peer, limit=args.limit, jobs=args.jobs, max_mib=args.max_mib
            )
    finally:
        await storage.close()


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--demo", action="store_true", help="exercise downloads and restart offline in a temporary directory"
    )
    mode.add_argument("--chat", help="one chat you may archive, using me, @username or a negative dialog ID")
    parser.add_argument("--session", type=Path, help="existing encrypted user session (required with --chat)")
    parser.add_argument("--output", type=Path, help="private archive directory (required with --chat)")
    parser.add_argument("--limit", type=int, default=100, help="newest messages per fresh scan (default 100)")
    parser.add_argument("--jobs", type=int, default=3, help="concurrent files, from 1 to 8 (default 3)")
    parser.add_argument(
        "--max-mib", type=int, default=512, help="skip unknown sizes and files over this many MiB (default 512)"
    )
    args = parser.parse_args(argv)
    if args.demo:
        if args.session or args.output:
            parser.error("--demo uses its own temporary directory and no session")
    elif not args.session or not args.output:
        parser.error("--chat requires both --session and --output")
    elif re.fullmatch(r"-[1-9][0-9]{0,18}", args.chat) and int(args.chat) >= -(2**63):
        args.chat = int(args.chat)
    elif args.chat != "me" and not re.fullmatch(r"@[A-Za-z][A-Za-z0-9_]{0,31}", args.chat):
        parser.error("choose me, @username or a negative dialog ID")
    if args.limit < 1 or args.max_mib < 1 or not 1 <= args.jobs <= 8:
        parser.error("--limit and --max-mib must be positive and --jobs must be between 1 and 8")
    return args


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        if args.demo:
            event_loop.run(demo())
            return 0
        summary = event_loop.run(live(args))
        print(summary)
        return int(bool(summary.failed))
    except KeyboardInterrupt:
        print("Interrupted. Rerun the same command to resume.", file=sys.stderr)
        return 130
    except ArchiveError as error:
        print(error, file=sys.stderr)
    except FloodWait as error:
        print(f"Telegram requested a pause. Resume after at least {max(1, error.seconds)} seconds.", file=sys.stderr)
    except Exception as error:
        print(f"Archive stopped ({type(error).__name__}). Check the session and archive, then rerun.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

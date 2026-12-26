"""Export unique web links from Saved Messages as JSON Lines. Try --demo without a login."""

from __future__ import annotations

import argparse
import json
import os
from collections.abc import AsyncIterable, AsyncIterator, Iterator
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlsplit

from miniproto import Client, ClientConfig, Message, Peer, event_loop
from miniproto.raw import types


def web_links(message: Message) -> Iterator[str]:
    """Read visible URLs and linked labels without following a link or fetching a preview."""
    encoded = None
    for entity in message.entities:
        if isinstance(entity, types.MessageEntityTextUrl):
            url = entity.url
        elif isinstance(entity, types.MessageEntityUrl):
            # Telegram counts UTF-16 code units, an emoji can occupy two
            if encoded is None:
                encoded = message.text.encode("utf-16-le")
            start = 2 * entity.offset
            end = start + 2 * entity.length
            if not 0 <= start < end <= len(encoded):
                continue
            try:
                url = encoded[start:end].decode("utf-16-le")
            except UnicodeDecodeError:
                continue
        else:
            continue
        if not url or any(c.isspace() or not c.isprintable() for c in url):
            continue
        try:
            parts = urlsplit(url)
            if parts.scheme in {"http", "https"} and parts.hostname and parts.username is None:
                yield url
        except ValueError:
            continue


async def bookmarks(messages: AsyncIterable[Message]) -> AsyncIterator[dict[str, str | int]]:
    """Keep the newest occurrence of each exact URL, preserving query strings and fragments."""
    seen: set[str] = set()
    async for message in messages:
        for url in web_links(message):
            if url not in seen:
                seen.add(url)
                yield {"message_id": message.id, "saved_at": message.date.astimezone(UTC).isoformat(), "url": url}


async def sample() -> AsyncIterator[Message]:
    """Supply two messages with three link entities and two distinct destinations."""
    link = "https://example.org/recipes#bread"
    peer = Peer(id=7, kind="self")
    yield Message(
        id=42,
        date=datetime(2026, 8, 24, 10, 30, tzinfo=UTC),
        peer=peer,
        text=f"🥖 {link}",
        entities=(types.MessageEntityUrl(offset=3, length=len(link)),),
    )
    yield Message(
        id=38,
        date=datetime(2026, 8, 22, 9, tzinfo=UTC),
        peer=peer,
        text="Recipe and video",
        entities=(
            types.MessageEntityTextUrl(offset=0, length=6, url=link),
            types.MessageEntityTextUrl(offset=11, length=5, url="https://example.org/watch?id=8"),
        ),
    )


async def export(messages: AsyncIterable[Message]) -> None:
    async for row in bookmarks(messages):
        print(json.dumps(row, ensure_ascii=False))


async def main(session: Path | None, limit: int, after: int) -> None:
    if session is None:
        await export(sample())
        return
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]), api_hash=os.environ["MINIPROTO_API_HASH"], session_path=session
    )
    async with Client(config) as client:
        if not await client.is_authorized() or (await client.get_me()).is_bot:
            raise SystemExit("Open a signed-in user session to read Saved Messages")
        await export(client.iter_history("me", limit=limit, min_id=after))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--demo", action="store_true", help="read two local sample messages")
    source.add_argument("--session", type=Path, help="existing encrypted user session")
    parser.add_argument("--limit", type=int, default=200, help="read up to this many messages, newest first")
    parser.add_argument("--after", type=int, default=0, help="only include messages with IDs above this boundary")
    args = parser.parse_args()
    if args.session is not None and not args.session.is_file():
        parser.error("--session must point to an existing file")
    if args.limit < 1 or args.after < 0:
        parser.error("--limit must be positive and --after must be nonnegative")
    event_loop.run(main(args.session, args.limit, args.after))

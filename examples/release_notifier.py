"""Preview a GitHub release announcement or post it once to a Telegram channel with --send."""

from __future__ import annotations

import argparse
import hashlib
import os
import re
from urllib.parse import quote

from miniproto import (
    AmbiguousRpcResult,
    Client,
    ClientConfig,
    FloodWait,
    InMemorySessionStorage,
    Message,
    Peer,
    event_loop,
)


def announcement(repo: str, tag: str) -> str:
    """Format a plain-text announcement with a link to the tag's release."""
    if not re.fullmatch(r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+", repo) or repo.split("/")[1] in {".", ".."}:
        raise ValueError("Use an owner/repository pair")
    if not 1 <= len(tag) <= 120 or tag in {".", ".."} or not all(c.isprintable() and not c.isspace() for c in tag):
        raise ValueError("Use a release tag of 1 to 120 characters without spaces")
    return f"{repo} {tag} is out\nhttps://github.com/{repo}/releases/tag/{quote(tag, safe='')}"


def delivery_id(channel_id: int, repo: str, tag: str) -> int:
    """Reuse the same signed 64-bit random_id when CI retries this exact release."""
    identity = f"{channel_id}\0{repo.lower()}\0{tag}".encode()
    return int.from_bytes(hashlib.blake2b(identity, digest_size=8).digest(), "little", signed=True) or 1


async def publish(client: Client, channel: Peer, repo: str, tag: str) -> Message:
    """Refuse a username that resolves to a private user or a basic group."""
    if channel.kind != "channel":
        raise ValueError("The destination must be a channel or supergroup")
    return await client.send_message(
        channel, announcement(repo, tag), random_id=delivery_id(channel.id, repo, tag), no_webpage=True
    )


async def send(username: str, repo: str, tag: str) -> None:
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_storage=InMemorySessionStorage(),
        flood_sleep_threshold=0,
    )
    async with Client(config) as client:
        await client.sign_in_bot(os.environ["MINIPROTO_BOT_TOKEN"])
        channel = await client.resolve_peer(username)
        message = await publish(client, channel, repo, tag)
        print(f"Published message {message.id} in {username}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--demo", action="store_true", help="preview a sample release without credentials")
    mode.add_argument("--send", metavar="@CHANNEL", help="post the release to this public channel or supergroup")
    parser.add_argument("--repo", help="GitHub owner/repository")
    parser.add_argument("--tag", help="release tag, for example v1.2.0")
    args = parser.parse_args()
    if args.demo:
        args.repo, args.tag = "example/bread-timer", "v1.2.0"
    if not args.repo or not args.tag:
        parser.error("Pass --repo and --tag, or use --demo")
    if args.send is not None and not re.fullmatch(r"@[a-zA-Z0-9_]+", args.send):
        parser.error("--send requires a public @username")
    try:
        preview = announcement(args.repo, args.tag)
    except ValueError as exc:
        parser.error(str(exc))
    if args.send:
        try:
            event_loop.run(send(args.send, args.repo, args.tag))
        except AmbiguousRpcResult:
            raise SystemExit("Telegram may have accepted the release. Check the channel before retrying.") from None
        except FloodWait as wait:
            raise SystemExit(f"Retry this release after {wait.seconds} seconds.") from None
    else:
        print(preview)

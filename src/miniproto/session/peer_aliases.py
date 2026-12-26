"""Shared canonical username handling for peer observations and lookup indexes."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from urllib.parse import parse_qs, unquote

_LINK_HOSTS = frozenset(("t.me", "telegram.me", "telegram.dog"))
_RESERVED_LINKS = frozenset(("addemoji", "addlist", "addstickers", "addstyle", "addtheme", "auction", "auth", "bg", "boost", "c", "call", "confirmphone", "contact", "giftcode", "invoice", "joinchat", "login", "m", "msg", "newbot", "nft", "proxy", "setlanguage", "share", "socks", "web"))  # fmt: skip


def parse_peer_link(value: str) -> tuple[str | None, bool]:
    """Extract a public username or international phone and the direct-message flag.

    Args:
        value: Telegram HTTPS, schemeless or ``tg:resolve`` link.
    """
    address, _, query = value.partition("#")[0].partition("?")
    address = address.casefold()
    parameters = parse_qs(query, keep_blank_values=True) if query else {}
    direct = "direct" in parameters
    if address in ("tg:resolve", "tg://resolve"):
        domains = parameters.get("domain", [])
        phones = parameters.get("phone", [])
        if len(domains) + len(phones) != 1:
            return None, False
        handle = domains[0].casefold() if domains else "+" + phones[0].strip().removeprefix("+")
    else:
        host, _, path = address.removeprefix("https://").removeprefix("http://").partition("/")
        if host in _LINK_HOSTS:
            handle = unquote(path.removeprefix("s/").partition("/")[0]).casefold()
            if handle in _RESERVED_LINKS:
                return None, False
        elif host.endswith(".t.me"):
            handle = host.removesuffix(".t.me")
            if len(handle) < 2 or handle == "www" or handle in _RESERVED_LINKS:
                return None, False
        else:
            return None, False
    if handle.startswith("+") and handle[1:].isascii() and handle[1:].isdigit() and not direct:
        return handle, False
    if not handle.isascii() or not handle.replace("_", "a").isalnum():
        return None, False
    return handle, direct


def normalize_username(value: str) -> str | None:
    """Canonicalize @handles and t.me URLs, returning ``None`` for empty input.

    Args:
        value: User-entered handle or supported t.me URL.
    """
    rendered = value.strip()
    if "." in rendered or ":" in rendered or "/" in rendered:
        handle, direct = parse_peer_link(rendered)
        if handle is None or direct or handle.startswith("+"):
            return None
        return handle
    return rendered.removeprefix("@").strip().casefold() or None


def peer_usernames(username: str | None, raw: Mapping[str, object] | None) -> tuple[str, ...]:
    """Return unique normalized primary and extra usernames carried by an entry.

    Args:
        username: Optional primary username.
        raw: Optional raw fields containing an extra username collection.
    """
    primary = normalize_username(username) if username else None
    extras = raw.get("usernames") if raw else None
    if isinstance(extras, (list, tuple)):
        if not extras or (len(extras) == 1 and username is not None and extras[0] == username):
            return (primary,) if primary else ()
    elif extras is None or isinstance(extras, (str, bytes)) or not isinstance(extras, Iterable):
        return (primary,) if primary else ()
    values = [primary] if primary else []
    for item in extras:
        if username is not None and item == username:
            continue
        normalized = normalize_username(str(item))
        if normalized and normalized not in values:
            values.append(normalized)
    return tuple(values)

"""Merge durable peer entries according to full-entity and partial-entity metadata rules."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, replace

from miniproto.session.models import PeerCacheEntry
from miniproto.types import PeerKind

PeerKey = tuple[PeerKind, int]
_FULL_OBSERVATION_REVISION_KEY = "_miniproto_full_observation_revision"


@dataclass(frozen=True, slots=True)
class PeerEntryMapMerge:
    """Merged peer map plus keys needed for incremental index reconciliation.

    Attributes:
        entries: Canonical peer map after applying incoming entries.
        affected_keys: Input keys whose updates may require index reconciliation.
        canonical_affected_keys: Existing canonical keys affected by updates.
        appended_keys: Canonical keys newly appended to the map.
    """

    entries: dict[PeerKey, PeerCacheEntry]
    affected_keys: tuple[PeerKey, ...]
    canonical_affected_keys: tuple[PeerKey, ...]
    appended_keys: tuple[PeerKey, ...]


def _full_observation_revision(peer: PeerCacheEntry) -> int:
    """Read full-observation authority, counting an unversioned full entry as its first observation

    Args:
        peer: Canonical peer entry whose full-observation revision is inspected.
    """
    raw = peer.raw or {}
    revision = raw.get(_FULL_OBSERVATION_REVISION_KEY, 0)
    return revision if type(revision) is int and revision > 0 else int(raw.get("_miniproto_complete") is True)


def merge_peer_entry(current: PeerCacheEntry, incoming: PeerCacheEntry) -> PeerCacheEntry:
    """Apply incoming peer metadata without downgrading an access hash.

    A full entry replaces raw metadata. Telegram's minimal users can only change the names and phone of another minimal user, whereas minimal channels authoritatively replace the title and usernames. Individual updates can explicitly replace names or phone without affecting the other fields. A full-observation revision survives partial merges, preserving knowledge of absent aliases.

    Args:
        current: Existing canonical peer cache entry.
        incoming: New entry whose completeness marker determines whether missing aliases clear existing values.
    """
    if incoming.updated_at < current.updated_at:
        return current if current.kind == incoming.kind else replace(current, kind=incoming.kind)
    previous_raw = current.raw or {}
    incoming_raw = dict(incoming.raw or {})
    complete = incoming_raw.get("_miniproto_complete") is True
    minimal = incoming_raw.get("_miniproto_min") is True
    revision = _full_observation_revision(current)
    if complete and not minimal:
        # A complete entity replaces the profile, keep the already detached incoming mapping
        raw = incoming_raw
        replace_names = replace_phone = True
        protect_user = False
    else:
        previous_full = bool(revision) or (bool(current.access_hash) and not previous_raw.get("_miniproto_min"))
        protect_user = minimal and previous_full and incoming.kind in {"user", "self"}
        replace_names = incoming_raw.get("_miniproto_replace_names") or complete or (minimal and not protect_user)
        replace_phone = (
            incoming_raw.get("_miniproto_replace_phone")
            or complete
            or (minimal and not protect_user and incoming.kind in {"user", "self"})
        )
        raw = {} if complete else dict(previous_raw)
        if protect_user:
            for field in ("first_name", "last_name", "title", "usernames"):
                incoming_raw.pop(field, None)
        elif replace_names:
            for field in ("first_name", "last_name", "title", "usernames"):
                raw.pop(field, None)
        if minimal and previous_full:
            incoming_raw.pop("_miniproto_min", None)
        if minimal and incoming.kind == "channel":
            raw.pop("linked_monoforum_id", None)
        if not complete and previous_raw.get("_miniproto_complete") is True:
            incoming_raw.pop("_miniproto_complete", None)
        raw.update(incoming_raw)
    raw.pop("_miniproto_replace_names", None)
    raw.pop("_miniproto_replace_phone", None)
    if incoming_raw.get("_miniproto_community"):
        # A minimal community can seed an address, a forbidden observation can withdraw it
        access_hash = (current.access_hash or incoming.access_hash) if minimal else incoming.access_hash
    else:
        access_hash = incoming.access_hash or current.access_hash or None
    for field in ("_miniproto_min_access_hash", "_miniproto_from_message"):
        if access_hash:
            raw.pop(field, None)
        elif field in previous_raw and field not in raw:
            raw[field] = previous_raw[field]
    revision += int(complete)
    raw.pop(_FULL_OBSERVATION_REVISION_KEY, None)
    if revision:
        raw[_FULL_OBSERVATION_REVISION_KEY] = revision
    observed = {} if replace_names else dict(current.username_observed_at or {})
    if not protect_user and incoming.username_observed_at:
        previous_times = current.username_observed_at or {}
        for alias, timestamp in incoming.username_observed_at.items():
            previous = previous_times.get(alias)
            observed[alias] = previous if previous is not None and previous > timestamp else timestamp
    username = current.username if protect_user else incoming.username
    phone = current.phone if protect_user else incoming.phone
    return PeerCacheEntry(
        id=incoming.id,
        kind=incoming.kind,
        access_hash=access_hash,
        username=username if replace_names else username or current.username,
        phone=phone if replace_phone else phone or current.phone,
        updated_at=max(current.updated_at, incoming.updated_at),
        raw=raw or None,
        username_observed_at=observed,
    )


def merge_peer_entries(
    existing: Iterable[PeerCacheEntry], incoming: Iterable[PeerCacheEntry]
) -> tuple[PeerCacheEntry, ...]:
    """Merge peer collections into canonical map insertion order.

    Args:
        existing: Current peer entries in canonical order.
        incoming: New peer entries to merge.
    """
    return tuple(merge_peer_entry_map(existing, incoming).values())


def merge_peer_entry_map(
    existing: Iterable[PeerCacheEntry], incoming: Iterable[PeerCacheEntry]
) -> dict[PeerKey, PeerCacheEntry]:
    """Merge peer collections into a map keyed by kind and Telegram ID.

    Args:
        existing: Current peer entries.
        incoming: New peer entries to merge.
    """
    return merge_peer_entry_map_with_metadata(existing, incoming).entries


def merge_peer_entry_map_with_metadata(
    existing: Iterable[PeerCacheEntry], incoming: Iterable[PeerCacheEntry]
) -> PeerEntryMapMerge:
    """Merge entries and report affected, canonical and newly appended keys.

    Self entries replace an equivalent user key, preserving the cache's single
    canonical representation for the authenticated account.

    Args:
        existing: Current peer entries in insertion order.
        incoming: New peer entries whose effects are tracked.
    """
    incoming_entries = tuple(incoming)
    affected_by_event: dict[PeerKey, None] = {}
    for entry in incoming_entries:
        if entry.kind == "self":
            affected_by_event.setdefault(("user", entry.id), None)
        key = (entry.kind, entry.id)
        affected_by_event.setdefault(key, None)

    merged: dict[PeerKey, PeerCacheEntry] = {}
    canonical_affected: dict[PeerKey, None] = {}
    for entry in existing:
        if entry.kind in {"user", "self"}:
            other: PeerKey = ("user" if entry.kind == "self" else "self", entry.id)
            if other in merged:
                # Older sessions could persist both aliases for the account
                previous = merged.pop(other)
                entry = merge_peer_entry(previous, replace(entry, kind="self"))
                affected_by_event.setdefault(("user", entry.id), None)
                affected_by_event.setdefault(("self", entry.id), None)
                canonical_affected.pop(("user", entry.id), None)
                canonical_affected.setdefault(("self", entry.id), None)
        key = (entry.kind, entry.id)
        merged[key] = entry
        if key in affected_by_event:
            canonical_affected.setdefault(key, None)

    appended: dict[PeerKey, None] = {}
    for entry in incoming_entries:
        if entry.kind == "user" and ("self", entry.id) in merged:
            entry = replace(entry, kind="self")
            affected_by_event.setdefault(("self", entry.id), None)
            canonical_affected.setdefault(("self", entry.id), None)
        promoted = None
        if entry.kind == "self":
            removed_key: PeerKey = ("user", entry.id)
            promoted = merged.pop(removed_key, None)
            canonical_affected.pop(removed_key, None)
            appended.pop(removed_key, None)
        key = (entry.kind, entry.id)
        current = merged.get(key)
        baseline = current or promoted
        merged[key] = entry if baseline is None else merge_peer_entry(baseline, entry)
        if current is None:
            canonical_affected.pop(key, None)
            canonical_affected[key] = None
            appended.pop(key, None)
            appended[key] = None
    return PeerEntryMapMerge(
        entries=merged,
        affected_keys=tuple(affected_by_event),
        canonical_affected_keys=tuple(canonical_affected),
        appended_keys=tuple(appended),
    )


__all__ = [
    "PeerEntryMapMerge",
    "PeerKey",
    "merge_peer_entries",
    "merge_peer_entry",
    "merge_peer_entry_map",
    "merge_peer_entry_map_with_metadata",
]

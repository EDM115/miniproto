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
    """Apply incoming peer metadata while preserving a missing access hash.

    A full entry marked ``_miniproto_complete`` replaces raw metadata and may clear username or phone values. Partial entries retain existing values where incoming aliases are empty, including their original alias observation times. An internal full-observation revision advances on full merges and survives partial merges, preserving knowledge of absent aliases.

    Args:
        current: Existing canonical peer cache entry.
        incoming: New entry whose completeness marker determines whether missing aliases clear existing values.
    """
    if incoming.updated_at < current.updated_at:
        return current if current.kind == incoming.kind else replace(current, kind=incoming.kind)
    incoming_raw = dict(incoming.raw or {})
    complete = incoming_raw.get("_miniproto_complete") is True
    raw = {} if complete else dict(current.raw or {})
    raw.update(incoming_raw)
    revision = _full_observation_revision(current) + int(complete)
    raw.pop(_FULL_OBSERVATION_REVISION_KEY, None)
    if revision:
        raw[_FULL_OBSERVATION_REVISION_KEY] = revision
    observed = {} if complete else dict(current.username_observed_at or {})
    for alias, timestamp in (incoming.username_observed_at or {}).items():
        observed[alias] = max(timestamp, (current.username_observed_at or {}).get(alias, timestamp))
    return PeerCacheEntry(
        id=incoming.id,
        kind=incoming.kind,
        access_hash=incoming.access_hash if incoming.access_hash is not None else current.access_hash,
        username=incoming.username if complete else incoming.username or current.username,
        phone=incoming.phone if complete else incoming.phone or current.phone,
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

    affected_set = set(affected_by_event)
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
        if key in affected_set:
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

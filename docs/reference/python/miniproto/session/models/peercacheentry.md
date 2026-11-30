---
title: "miniproto.session.models.PeerCacheEntry"
description: "Durable peer lookup metadata with a shallow-copied optional raw-field mapping."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.session.models.PeerCacheEntry"
source_path: "src/miniproto/session/models.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/models.py#L175"
aliases: ["miniproto.PeerCacheEntry","miniproto.session.PeerCacheEntry"]
module: "miniproto.session.models"
---

## `miniproto.session.models.PeerCacheEntry`

```python
PeerCacheEntry(id: int, kind: PeerKind, access_hash: int | None = None, username: str | None = None, phone: str | None = None, updated_at: datetime = _utc_now(), raw: Mapping[str, Any] | None = None, username_observed_at: Mapping[str, datetime] | None = None) -> None
```

Durable peer lookup metadata with a shallow-copied optional raw-field mapping.

`raw` is copied at its outer mapping level, so nested raw values remain
mutable. `phone` is hidden from `repr` and optional access hashes remain
absent for minimal Telegram peers.

**Attributes:**

- **id** (<code>int</code>) – Positive Telegram peer identifier.
- **kind** (<code>[PeerKind](/reference/python/miniproto/types/peerkind/)</code>) – Peer category used to construct input peers.
- **access_hash** (<code>int | None</code>) – Optional access hash required for some peer operations.
- **username** (<code>str | None</code>) – Optional public username.
- **phone** (<code>str | None</code>) – Optional private phone number, hidden from `repr`.
- **updated_at** (<code>datetime</code>) – Last-known peer metadata timestamp; aware input retains its timezone.
- **raw** (<code>Mapping[str, Any] | None</code>) – Optional shallow-copied extra raw fields; nested values remain mutable.
- **username_observed_at** (<code>Mapping[str, datetime] | None</code>) – Last observation time per normalized username, independent of general metadata freshness. `None` derives times for aliases supplied to this constructor, an empty mapping leaves every alias unverified.

**Raises:**

- <code>ValueError</code> – If the peer ID is not positive.

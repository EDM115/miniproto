# miniproto.session.models.UpdateState

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/models/updatestate/

## `miniproto.session.models.UpdateState`

```python
UpdateState(pts: int = 0, qts: int = 0, seq: int = 0, date: datetime = _utc_now()) -> None
```

Non-negative Telegram update cursors and their associated server timestamp.

All counters default to zero and `date` defaults to current UTC time.

**Attributes:**

- **pts** (<code>int</code>) – Global persistent timestamp cursor.
- **qts** (<code>int</code>) – Secret-chat timestamp cursor.
- **seq** (<code>int</code>) – Global update sequence cursor.
- **date** (<code>datetime</code>) – Latest server timestamp; aware input retains its timezone and naive input assumes UTC.

**Raises:**

- <code>ValueError</code> – If any counter is negative.

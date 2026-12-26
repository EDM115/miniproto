---
title: "miniproto.session.models.UserIdentity"
description: "Durable Telegram user identity with optional private contact metadata."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.session.models.UserIdentity"
source_path: "src/miniproto/session/models.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/models.py#L115"
aliases: ["miniproto.UserIdentity","miniproto.session.UserIdentity"]
module: "miniproto.session.models"
---

## `miniproto.session.models.UserIdentity`

```python
UserIdentity(id: int, access_hash: int | None = None, is_bot: bool = False, username: str | None = None, phone: str | None = None, first_name: str | None = None, last_name: str | None = None, is_premium: bool = False) -> None
```

Durable Telegram user identity with optional private contact metadata.

`phone` is intentionally hidden from `repr`. `access_hash` is absent
when Telegram did not provide one.

**Attributes:**

- **id** (<code>int</code>) – Positive Telegram user identifier.
- **access_hash** (<code>int | None</code>) – Optional access hash needed to address the user.
- **is_bot** (<code>bool</code>) – Whether Telegram identifies this user as a bot.
- **username** (<code>str | None</code>) – Optional public username.
- **phone** (<code>str | None</code>) – Optional private phone number, hidden from `repr`.
- **first_name** (<code>str | None</code>) – Optional profile first name.
- **last_name** (<code>str | None</code>) – Optional profile last name.
- **is_premium** (<code>bool</code>) – Whether Telegram reported an active Premium subscription.

**Raises:**

- <code>ValueError</code> – If the user ID is not positive.

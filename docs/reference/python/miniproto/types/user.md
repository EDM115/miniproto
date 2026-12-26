---
title: "miniproto.types.User"
description: "Normalized Telegram user returned by peer and authorization helpers."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.types.User"
source_path: "src/miniproto/types.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/types.py#L37"
aliases: ["miniproto.User"]
module: "miniproto.types"
---

## `miniproto.types.User`

```python
User(id: int, access_hash: int | None = None, is_bot: bool = False, username: str | None = None, phone: str | None = None, first_name: str | None = None, last_name: str | None = None, is_self: bool = False, raw: object | None = None, is_premium: bool = False) -> None
```

Normalized Telegram user returned by peer and authorization helpers.

**Attributes:**

- **id** (<code>int</code>) – Telegram user identifier.
- **access_hash** (<code>int | None</code>) – Optional hash used to address the user.
- **is_bot** (<code>bool</code>) – Whether the account is a bot.
- **username** (<code>str | None</code>) – Optional public username.
- **phone** (<code>str | None</code>) – Optional phone number supplied by Telegram.
- **first_name** (<code>str | None</code>) – Optional first name.
- **last_name** (<code>str | None</code>) – Optional last name.
- **is_self** (<code>bool</code>) – Whether this is the authorized account.
- **is_premium** (<code>bool</code>) – Whether Telegram reported an active Premium subscription.
- **raw** (<code>object | None</code>) – Optional underlying TL object for low-level inspection.

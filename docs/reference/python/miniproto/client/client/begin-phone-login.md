---
title: "miniproto.client.Client.begin_phone_login"
description: "Start a step-by-step login for an interactive UI or a command-line prompt."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.begin_phone_login"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L750"
aliases: ["miniproto.Client.begin_phone_login"]
module: "miniproto.client"
---

## `miniproto.client.Client.begin_phone_login()`

```python
begin_phone_login(phone: str) -> PhoneLogin
```

Start a step-by-step login for an interactive UI or a command-line prompt.

**Parameters:**

- **phone** (<code>str</code>) – International phone number including the country code.

**Returns:**

- <code>[PhoneLogin](/reference/python/miniproto/auth/login/phonelogin/)</code> – The active `PhoneLogin`. Inspect its stage before asking for a code. Telegram may authorize a saved future token immediately, request two-step verification, or require email setup.

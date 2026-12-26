---
title: "miniproto.auth.login.PhoneLogin.sign_up"
description: "Create an account when Telegram explicitly requests registration."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.login.PhoneLogin.sign_up"
source_path: "src/miniproto/auth/login.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/login.py#L242"
aliases: ["miniproto.PhoneLogin.sign_up","miniproto.auth.PhoneLogin.sign_up"]
module: "miniproto.auth.login"
---

## `miniproto.auth.login.PhoneLogin.sign_up()`

```python
sign_up(first_name: str, last_name: str = '', *, accept_terms: bool = False, no_joined_notifications: bool = False) -> types.AuthAuthorization
```

Create an account when Telegram explicitly requests registration.

**Parameters:**

- **first_name** (<code>str</code>) – New account's first name.
- **last_name** (<code>str</code>) – Optional last name.
- **accept_terms** (<code>bool</code>) – Set only after the person has reviewed and accepted any returned terms.
- **no_joined_notifications** (<code>bool</code>) – Request that Telegram suppress notifications to contacts.

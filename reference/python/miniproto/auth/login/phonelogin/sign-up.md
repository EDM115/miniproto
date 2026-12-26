# miniproto.auth.login.PhoneLogin.sign_up()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin/sign-up/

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

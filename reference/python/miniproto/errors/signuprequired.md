# miniproto.errors.SignUpRequired

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/signuprequired/

## `miniproto.errors.SignUpRequired`

```python
SignUpRequired(message: str = 'sign-up required', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md)</code>

Authentication flow requires creating a Telegram account first.

Create a sign-up-required failure with status code 401.

**Parameters:**

- **message** (<code>str</code>) – Telegram sign-up requirement text.
- **request** (<code>object | None</code>) – Optional sign-in request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.

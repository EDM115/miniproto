# miniproto.errors.InvalidCode

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/invalidcode/

## `miniproto.errors.InvalidCode`

```python
InvalidCode(message: str = 'invalid phone code', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md)</code>

Authentication flow failure for a missing, expired or invalid phone code.

Create an invalid-code failure with status code 400.

**Parameters:**

- **message** (<code>str</code>) – Phone-code failure text.
- **request** (<code>object | None</code>) – Optional sign-in request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.

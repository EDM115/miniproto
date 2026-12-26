# miniproto.auth.service.AuthService.select_current_dc()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/select-current-dc/

## `miniproto.auth.service.AuthService.select_current_dc()`

```python
select_current_dc() -> DCOption
```

Select an endpoint for the persisted DC, preferring non-media candidates.

**Raises:**

- <code>[InvalidDatacenter](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invaliddatacenter.md)</code> – If the session has no saved DC options.
- <code>ValueError</code> – If the saved options contain no endpoint for the current DC.

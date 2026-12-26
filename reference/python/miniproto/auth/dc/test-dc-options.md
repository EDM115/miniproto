# miniproto.auth.dc.TEST_DC_OPTIONS

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/dc/test-dc-options/

## `miniproto.auth.dc.TEST_DC_OPTIONS`

```python
TEST_DC_OPTIONS: tuple[DCOption, ...] = tuple(DCOption(id=dc_id, ip_address=f'test-dc-{dc_id}.telegram.local', port=443, static=True) for dc_id in range(1, 6))
```

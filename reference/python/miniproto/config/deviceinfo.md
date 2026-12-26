# miniproto.config.DeviceInfo

Source: https://edm115.github.io/miniproto/reference/python/miniproto/config/deviceinfo/

## `miniproto.config.DeviceInfo`

```python
DeviceInfo(device_model: str = 'miniproto', system_version: str = 'unknown', app_version: str = '0.3.0', lang_code: str = 'en', system_lang_code: str = 'en') -> None
```

Application and device identity sent when initializing a Telegram session.

Defaults identify this library without probing the host system. Supply platform-specific values to customize the metadata sent to Telegram.

**Attributes:**

- **device_model** (<code>str</code>) – Human-readable device model sent in Telegram initialization, defaulting to `"miniproto"`.
- **system_version** (<code>str</code>) – Operating-system version label sent to Telegram, defaulting to `"unknown"`.
- **app_version** (<code>str</code>) – Application version label sent to Telegram, defaulting to `"0.3.0"`.
- **lang_code** (<code>str</code>) – Preferred interface language code, defaulting to `"en"`.
- **system_lang_code** (<code>str</code>) – Device system language code, defaulting to `"en"`.

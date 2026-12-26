# miniproto.session.strings.SessionString

Source: https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstring/

## `miniproto.session.strings.SessionString`

Bases: <code>str</code>

Session contents with a redacted `repr`.

Printing, formatting or converting the value with `str` exposes its contents, including bearer credentials in unprotected formats.

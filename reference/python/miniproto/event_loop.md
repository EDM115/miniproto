# miniproto.event_loop

Source: https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/

## `miniproto.event_loop`

Explicit optimized asyncio event-loop selection.

## Functions

- [`backend_name()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/backend-name.md) — Return the optimized event-loop package selected for this platform.
- [`backend()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/backend.md) — Load and return the optimized backend module when it is available.
- [`backend_version()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/backend-version.md) — Return the installed optimized backend version, if available.
- [`optimized_available()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/optimized-available.md) — Return whether the platform's optimized event-loop backend can be loaded.
- [`installed()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/installed.md) — Return whether :func:`install` last installed a legacy backend policy.
- [`install_error()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/install-error.md) — Return the most recent explicit-install or backend-load error, if any.
- [`install()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/install.md) — Install the backend's deprecated global policy on Python before 3.16.
- [`new_event_loop()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/new-event-loop.md) — Create and register an optimized loop, falling back to asyncio's loop.
- [`run()`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop/run.md) — Run one coroutine with an optimized `asyncio.Runner` when possible.

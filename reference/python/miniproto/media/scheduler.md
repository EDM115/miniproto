# miniproto.media.scheduler

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/

## `miniproto.media.scheduler`

Coordinate fair, byte-bounded media transfers per data centre, direction and optional group of clients.

## Types and constants

- [`MediaDirection`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediadirection.md) — Public type alias `miniproto.media.scheduler.MediaDirection`.
- [`MediaPriority`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediapriority.md) — Public type alias `miniproto.media.scheduler.MediaPriority`.
- [`MediaSizeClass`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediasizeclass.md) — Public type alias `miniproto.media.scheduler.MediaSizeClass`.
- [`MEDIA_SCHEDULER_UNIT`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/media-scheduler-unit.md) — Public attribute `miniproto.media.scheduler.MEDIA_SCHEDULER_UNIT`.
- [`MEDIA_LARGE_FILE_THRESHOLD`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/media-large-file-threshold.md) — Public attribute `miniproto.media.scheduler.MEDIA_LARGE_FILE_THRESHOLD`.
- [`DEFAULT_DOWNLOAD_SMALL_LIMIT`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/default-download-small-limit.md) — Public attribute `miniproto.media.scheduler.DEFAULT_DOWNLOAD_SMALL_LIMIT`.
- [`DEFAULT_DOWNLOAD_LARGE_LIMIT`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/default-download-large-limit.md) — Public attribute `miniproto.media.scheduler.DEFAULT_DOWNLOAD_LARGE_LIMIT`.

## Classes

- [`MediaSchedulerSnapshot`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediaschedulersnapshot.md) — Snapshot of byte usage and transfer counts for one DC/direction scheduler.
- [`MediaBudget`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediabudget.md) — Share a ceiling on in-flight media request bytes across clients on one event loop.
- [`MediaPermit`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediapermit.md) — A charged scheduler reservation that must eventually be released.
- [`MediaTransfer`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediatransfer.md) — A caller-owned transfer registration that can acquire fair media permits.
- [`MediaSchedulerRegistry`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediaschedulerregistry.md) — Own lazy per-DC schedulers and create lifecycle-managed media transfers.

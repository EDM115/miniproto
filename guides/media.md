# Media transfers

Source: https://edm115.github.io/miniproto/guides/media/

## Choose an operation

| Goal                       | API                                              | What you get                                                       |
| -------------------------- | ------------------------------------------------ | ------------------------------------------------------------------ |
| Send a document or photo   | `await client.send_file(peer, source)`           | A normalized message after the final send                          |
| Read an entire small file  | `await client.download_media(media)`             | A result whose `data` contains the bytes                           |
| Save a large file          | `await client.download_media(media, path)`       | A completed destination with coverage checks                       |
| Inspect part of a file     | `client.iter_download(media, offset=…, limit=…)` | An ordered async iterator of bytes                                 |
| Share capacity across bots | `ClientConfig(media_budget=budget, …)`           | One additional limit across participating clients on the same loop |

Start with the [transfer recipes](https://edm115.github.io/miniproto/recipes/transfers.md) for executable functions. The sections below explain how Telegram's limits and local resource controls interact.

## Upload

Use `Client.send_file(peer, file, caption="...")` for a standard upload. By default the client uploads a document in 512 KiB parts, with up to eight active part saves. Files through 10 MiB use `upload.saveFilePart()`, an ordered MD5 checksum and `InputFile`. Larger files use `upload.saveBigFilePart()` and `InputFileBig`. The client then calls `messages.sendMedia()`. A requested quick acknowledgement applies to that final call. Always await the result.

Up to two dedicated media lanes are available by default. A single part can reuse one warm lane. `media_lanes=0` requests the main sender for same-DC traffic. A positive lane count controls connections independently from the number of concurrent requests. For a raw upload without a message, use [upload_file](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/upload-file.md).

For uploads, `max_buffer_size` checks the requested `part_size * concurrency`. A regular reader can also queue up to `max(2, concurrency)` parts. Buffers and streamed sources avoid that queue. Automatic part growth, application buffers and protocol packets can increase actual memory use.  
Measured uploads accept paths, bytes, readers and synchronous or asynchronous iterables of byte chunks. Short reads are combined. EOF before the measured size raises `MediaUploadError`. Blocking reads and iteration run in workers. Keep each source unchanged until the final send and let a blocked reader return before expecting cancellation to finish. Caller-owned readers stay open.  
Unknown-length inputs normally spool first. This lets the client choose a file method, upload photos and enforce a size ceiling before saving parts. The default cap is 4,000 parts. `part_size` must be a whole KiB divisor of 512 KiB. Measured inputs can increase it up to that maximum. With `upload_limit_parts="app_config"` the client asks Telegram for the current limit, preferring the Premium value only for a known Premium account. A numeric override sets an explicit cap. Low-level `max_file_parts=None` removes the spool cap, so use it only with your own input limit.

### Start before the producer finishes

Pass `streaming=True` for a new document when waiting for a full spool is undesirable. Full parts go out immediately with a total of `-1`. A final short part or empty marker completes the upload after all preceding saves succeed. This always uses the big-file method, even for small documents. It cannot upload a photo, reuse a file ID, grow the chosen part size or reconstruct a missing part after the stream has gone by. The progress callback receives `(completed_bytes, None)` until the total is known. See [Telegram's streamed uploads](https://core.telegram.org/api/files#streamed-uploads).  
All modes serialize progress delivery. While an async callback is running, accepted bytes accumulate for its next call. The upload waits for final progress. Keep the callback inexpensive.

### Repair a missing part

Telegram may accept an upload and later report a particular part missing on `messages.sendMedia()`. For a single unchanged replayable source, the client can save that specific part again and retry the same send with the original file ID, message `random_id` and flags. One logical send delivers at most one quick-ACK callback. Each part can be repaired once, bounded by `max_retries`.  
A separate thumbnail or video cover, streamed data, changed or unavailable bytes, `retry=False` or an exhausted repair budget prevents that repair. The original source must remain available until the final send completes.

### Reuse an existing file

Eligible photos and documents expose `media.file_id`. Pass the `mpf1_` string to `client.send_file()` to reuse an attachment without uploading it. Photos select the largest declared variant, including the final progressive size. Telegram represents videos, audio, stickers and ordinary files as documents with different attributes. The local identifier is encoded data containing an access hash and reference. Treat it as sensitive and scoped to the issuing account. A decoded ID cannot grant permission. Known forwarding restrictions, attachment self-destruction and a positive message auto-delete timer prevent portable IDs, shared range caching and saving to a destination.  
[Telegram's message deadline](https://core.telegram.org/constructor/message) is `date + ttl_period`. A short send reply can carry the same timer. If you hold the message or its bytes in your own process, remove them at expiry. Keep the enclosing message or normalized attachment when passing it to a helper. An isolated raw file location carries no forwarding or expiry metadata.

Do not confuse the reusable string with the integer `file_id=` option, which identifies a new upload's temporary parts.

## Download

Use `Client.download_media(media, destination=None)` for a standard download. It resolves public `Media`, miniproto file IDs, raw `MessageMediaDocument`, `MessageMediaPhoto`, `Document`, `Photo` or generated `InputFileLocation` objects into `upload.getFile()` requests. With no destination, it returns bytes in `MediaDownloadResult.data`; a path destination writes to disk.  
Public media operations require a connected client before creating lanes or scheduler registrations. Path destinations grow as downloaded chunks are written, declared sizes and limits do not preallocate disk space. Size metadata still controls requested coverage and progress, so applications should validate their own accepted download sizes.

With `resume=True`, the client trusts bytes already in the destination. If the file already covers a requested limit, the operation makes no file request and truncates the path to that limit on success. If more data is needed, the client resumes from the last 1 KiB boundary and re-downloads the unaligned tail. A failed download restores the original contents, including that tail. New downloads use a private temporary sibling. Success publishes the completed file atomically and retains an existing target’s POSIX access bits. A symbolic link keeps pointing to its target. Other hard links to the old inode keep their previous contents. Once final publication starts, the client waits for and returns its outcome.

Downloads default to six in-flight requests across up to two lanes, with 512 KiB initial parts, adaptive growth up to 1 MiB and an 8 MiB rolling window. `max_in_flight_bytes` or its `max_buffer_size` alias bounds the outstanding and reorder window. A full in-memory result, cache, read-ahead, verification buffers, writer and transport require additional memory.  
A fresh known-size path download can write later ranges at their final offsets in its private staging file while an early part is still pending. Publication requires complete, validated coverage. Resumed destinations, borrowed writers and iterators keep their sequential semantics. A single-request transfer also rejects early EOF when the target size is known.

The 8 MiB window applies to one transfer. All transfers from one client also share byte-weighted schedulers keyed by `(target DC, direction)`. Download and upload traffic use separate budgets. Each request reserves bytes in 64 KiB units while its RPC runs; retry and flood sleeps keep the transfer's local slot but release the shared permit. The defaults are 16 MiB for downloads and 8 MiB for uploads per DC, configured with `ClientConfig.media_download_max_in_flight_bytes_per_dc` and `ClientConfig.media_upload_max_in_flight_bytes_per_dc`. These values are separate from `media_max_buffer_size` and `max_in_flight_bytes`.

Schedulers use deficit round robin across transfers. Foreground requests get priority. After eight foreground grants, a scheduler tries a background queue head first; it grants that request only when its deficit, byte budget and operation limit fit. If the background head does not fit, the scheduler tries foreground work.

For downloads, the scheduler applies Telegram's 20 MiB small/large same-DC operation classes. Explicit `ClientConfig.media_download_small_queue_limit` and `media_download_large_queue_limit` values take precedence. Otherwise, miniproto uses fallback limits of five small and two large transfers, then updates them when `help.getAppConfig()` supplies `small_queue_max_active_operations_count` or `large_queue_max_active_operations_count`. Missing dynamic values do not set capacity to zero. `FILE_MIGRATE_X` moves the transfer registration and future permits to the target DC without changing the main session.

`Client.iter_download(media, ...)` exposes the same ordered engine as an async byte iterator. It accepts the range, precision, part-size, concurrency, lane, retry, cache, read-ahead, reference-refresh and integrity options from `download_media()`, but it has no destination and does not accept `resume` or bot `multi_session`. Resume a stream by setting `offset`. The iterator yields the first verified part before later requests finish. It holds out-of-order results until their predecessors arrive, and `max_in_flight_bytes` bounds requested but unyielded data and the reorder buffer. Verifier overfetch, cache/read-ahead, transport and destination memory use separate allowances.

Call `await iterator.aclose()` or use `async with contextlib.aclosing(iterator):` to close early and cancel and join iterator-owned part tasks. A bare `break` from `async for` does not close the iterator at that point. Closing the iterator does not cancel shared range-cache fetches. The cache owns those tasks and retains cached bytes until eviction or `await cache.clear()`, which cancels pending cache producers and clears entries. `download_file()` and `download_media()` use the same engine and a destination writer, so they share its range validation, migration, refresh, CDN, retry, ordering and integrity behavior.

Bot downloads can use auxiliary authorization keys with `multi_session=True`. Miniproto uses one session through 50 MiB, two through 250 MiB and four above 250 MiB. The option is off by default and applies only to complete, known-size bot downloads. For user accounts, resumed or ranged downloads, and unknown-size inputs, miniproto logs an error and uses one session. It creates auxiliary sessions only when the file size needs them. Each one issues one 1 MiB request at a time and does not poll or receive updates.

Auxiliary sessions keep their storage for later downloads and process restarts. The workers open independent file handles onto one temporary file and write their assigned ranges at their final offsets. Once every range and file identity has been checked, a path destination is flushed, synced and atomically replaced. An in-memory result reads the temporary file once. A caller-owned stream receives one sequential copy and flush. Failure cleanup joins workers and any finalization already in progress before removing staging files and disconnecting auxiliary clients. A finalization that has already started can complete during cancellation. Cleanup preserves the original failure or cancellation, disconnect errors are logged. Main-client shutdown also runs auxiliary cleanup. With `EncryptedSQLiteSessionStorage("bot.sqlite", ...)`, sibling storage names are `bot-download-1.sqlite` through `bot-download-3.sqlite`. Pass the bot token through `ClientConfig(..., bot_token=token)` when a missing auxiliary session may need authorization after restart. A token passed to `sign_in_bot(token)` stays in memory only for that client lifetime. Built-in in-memory and encrypted SQLite storage support sibling sessions, custom storage without sibling support logs an error and uses one session.

Media pools are keyed by operation and target DC. The client prefers eligible media endpoints and establishes usable foreign authorization once per account, DC and key generation. Lanes open as needed. A burst of small requests can reuse a connected lane instead of waiting for another socket. Selection considers active requests, outstanding bytes and the per-sender pending limit. A bulk transfer can still open more connections. The default idle close time is 120 seconds. Set `ClientConfig.media_idle_close=None` to keep lanes open for the client lifetime. A reset on one lane leaves independent senders available. `FILE_MIGRATE_X` moves the relevant media work without moving the main login.

### Wire ranges

Ordinary `upload.getFile()` requests use 4 KiB alignment, limits that divide 1 MiB and a single 1 MiB segment per RPC. The planner can select precise mode for finer alignment. With explicit `precise=True`, a whole-KiB part through 1 MiB is valid, including non-power-of-two sizes. The planner splits requests at segment boundaries and slices returned data to the requested range.  
A Telegram-proxied web document, album cover or map goes through `upload.getWebFile()` on the configured web-file DC. This user-only path never fetches a supplied URL directly. Timestamped group-call stream locations retrieve a single segment. Joining the call, choosing the clock and decoding the stream remain application work.

### Pressure and retries

Concurrent downloads treat `FLOOD_WAIT` as a pacing signal. The flooded request sleeps while holding its window slot, so miniproto does not launch replacement work into that slot. Other active requests continue. Flood retries use a separate cap of 16 per part and do not consume `max_retries`. `FLOOD_WAIT_0` sleeps for at least 1 second; each flood sleep adds at most 0.3 seconds of jitter.

Generic floods pause adaptive-window growth but do not shrink the window. After a cooldown, eight clean request completions increase the window by one. Disconnects and timeouts reduce it by one. `FloodPremiumWait` switches the adaptive window to one request for the rest of the transfer and prevents further window growth.

Downloads fill the initial request window immediately. With the default `launch_stagger=True`, a flood wait enables pacing for subsequent launches. The pacer estimates a rate from recent completions and caps its added spacing at 250 ms. Pacing is skipped when the active window is one. Large downloads sample bytes received over elapsed wall time and try larger chunks up to 1 MiB. A regression returns the part size to the best observed value. Set `adaptive_part_size=False` to keep the chunk size fixed or `adaptive_concurrency=False` to keep the request window fixed.

### Cache byte ranges

For range-style workflows, pass `range_cache=True` or a `DownloadRangeCache` plus an optional `read_ahead_bytes` budget. Both high-level download APIs derive an automatic canonical file ID from the resolved document/photo location, including its type, ID, access hash, file reference and thumbnail. A supplied `Media.file_id` cannot name a different raw attachment's cache entries. Size, filename, MIME metadata and alternate JSON spellings do not partition the same effective location. Legacy locations without a supported file-ID encoding have no automatic key. Raw `download_file()` callers can pass `range_cache_key`, they own its correspondence to the requested location.

Read-ahead is disabled for open-ended streams (`limit=None`) and ranges that reach or pass the known file end. Miniproto records `media.download.read_ahead_disabled` when it disables read-ahead. Background prefetch is capped at 32 tasks. Overlapping prefetches from one transfer share a single background scheduler registration. Path-backed writes use a threaded writer on sequential and concurrent downloads. Each destination `write()` must accept the full payload, a short write raises `MediaDownloadError`. Known-size concurrent downloads require every requested byte range to be received and committed before success. An empty or short response before the target end raises `MediaDownloadError`. Failure or cancellation joins owned part and writer tasks before discarding its own staging file or restoring the open resumed file to its original contents. Secondary progress or write acknowledgement errors during unwind cannot skip cleanup or replace the original failure, and progress callbacks remain cancellable. Filesystem rollback failures are logged without replacing the original error or cancellation. Resume does not compare the retained prefix with the remote file, so verify that it belongs to the same file when integrity matters. Progress callbacks run at most once per 250 ms or 8 parts. The final callback runs only after complete coverage and destination flush.

Caching is off by default. On `Client.download_media()` and `Client.iter_download()`, `range_cache=True` or an active read-ahead request selects a cache for the current client and login. The cache defaults to 64 MiB. Changing `range_cache_max_bytes` resizes the same cache and evicts the oldest completed ranges first. Login changes detach it immediately. Disconnect waits for its pending work to stop.  
For low-level `download_file()`, `download_media()`, `iter_download()` and `iter_download_media()`, pass a `DownloadRangeCache` instance to enable caching or read-ahead. An explicit cache belongs to you. Create a separate one per account and Telegram environment. Reusing an instance lets callers share pending reads and completed bytes, even if they use different clients. Stop consumers and call `await cache.clear()` before disconnecting its producer. Clearing cancels and joins pending producers and discards late results. Cached data is not zeroized. The cache retains 32-byte key digests and limits completed ranges by both `max_bytes` and `max_entries`, which defaults to 4,096. The byte limit covers payloads. Pending fetch counts follow caller concurrency.

### Renew an expired reference

A [file reference](https://core.telegram.org/api/file-references) can expire while an ID remains valid. The client remembers the latest nonempty reference and up to four recent origins per observed attachment. It can reuse a newer value or issue a targeted read after a rejection. Concurrent renewals for the same entry are serialized. Matching checks include type, ID and access hash. The requested thumbnail or variant stays intact. If an edited message substituted another file, a download fails instead of quietly switching content.  
Supported origins include ordinary, channel, scheduled and quick-reply messages, stories, profiles, sticker sets, themes, wallpaper and selected business and bot assets. The layer-238 implementation supports selected paths for **24 automatic refresh actions** plus **four explicit actions**. The [coverage report](https://edm115.github.io/miniproto/concepts/protocol-coverage.md#how-file-reference-coverage-was-counted) explains the excluded contexts. Protected, self-destructing and auto-deleting attachments cannot populate reusable entries. The reference cache is cleared on login changes and disconnect.  
A reusable document or photo send can refresh and retry with its existing random ID when policy permits. For a download, a caller can supply a `file_reference_refresher`. Keep the original file and variant and change only the expired reference.

### Handle an album rejection

For a plain `Client.invoke()` call, an explicit `FILE_REFERENCE_EXPIRED`, `FILE_REFERENCE_INVALID` or `FILE_REFERENCE_EMPTY` response can trigger renewal. The [Telegram map](https://core.telegram.org/api/file-references#outgoing-traversers) describes which input fields lead to a file. The layer-238 generator derives these fields from the schema. For `FILE_REFERENCE_1_EXPIRED` on `messages.sendMultiMedia()`, the client chooses the second album item, even if the first also has a video cover. The same index rule applies to the `extended_media` vector of a paid-media collection. An unnumbered rejection selects the first eligible location.  
The client rebuilds only the affected fields. It preserves sibling objects, captions and random IDs. Each position gets at most one renewal within `max_request_retries`. Unavailable sources, invalid indexes and a second rejection of the same position return the RPC error. Use immutable tuples for vectors. The traversal stops at 64 nested levels or 4,096 objects. It never follows an arbitrary query wrapper.  
Use `await client.invoke(request, refresh_file_references=False)` when you need to handle a file error yourself. Automatic renewal also stays off for `retry=False`, paid-delivery authorization and calls outside the current login. This recovery requires an explicit rejection from Telegram. A timeout alone cannot trigger it.

### Supply a sensitive source explicitly

Use [file_reference_refresher](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/file-reference-refresher.md) when you deliberately want to let a particular download renew from a webpage, an already revealed paid-media message, a single admin event or one Stars transaction. These contexts can include a private URL or a transaction identifier. The automatic cache excludes them.  
For example, use the `WebPage` you already received from Telegram. Pick an attached document from that page. Construct the one-use callback on the same authorized client that will download it.

```python
from pathlib import Path

from miniproto import Client
from miniproto.raw import types


async def save_page_document(client: Client, page: types.WebPage, path: Path) -> None:
    if not isinstance(page.document, types.Document):
        raise ValueError("This page has no downloadable document")
    renew = client.file_reference_refresher(page)
    await client.download_media(page.document, path, file_reference_refresher=renew)
```

Creating a refresher makes no network request. On first use it consumes the locator, including on failure or cancellation, and checks the returned file's identity before accepting replacement bytes. Use a fresh callback for a new download. The webpage getter goes through Telegram. The client never connects directly to the URL. A paid-media read requires an already visible attachment and never buys or unlocks content.  
For an admin event use an unfiltered `ChannelsGetAdminLog` with an empty query, `limit=1` and the same positive ID as both bounds. For a transaction use `PaymentsGetStarsTransactionsByID` with one `InputStarsTransaction` and the original refund and currency flags. If a single-item read has no exact match, renewal stops. Restrict these operations to authorized requests and keep the locator private.

### Verify ordinary downloads

Ordinary non-CDN downloads can opt into Telegram's `upload.getFileHashes()` verification with `verify_plain_hashes=True`; the default is off. Miniproto validates and caches hash metadata by file-location identity, fetches missing coverage through the same target-DC media context, then checks SHA-256 before yielding a part or writing it. A complete hash interval inside the received bytes is checked locally. At a partial boundary, miniproto fetches the full interval and compares the overlap before releasing the requested bytes. Invalid intervals, gaps, contradictory overlaps, response loops, location changes and digest mismatches raise `MediaIntegrityError` with only the non-secret offset and length. CDN verification is mandatory; CDN integrity failures raise `CdnIntegrityError`. With plain verification off, miniproto sends no `upload.getFileHashes()` requests.  
Plain verification admits at most 4,096 entries in one hash response, including duplicates, and retains at most 65,536 distinct intervals per location identity. These are local resource policies, independent of Telegram limits and the plaintext cache. Exceeding either raises `MediaIntegrityError`. Metadata commits only after the bounded batch passes duplicate and overlap checks, retained contradiction history is not evicted. Ordered interval lookup avoids rescanning the full history for each hash.

## CDN

When `upload.getFile()` returns `upload.fileCdnRedirect`, miniproto keeps `upload.getCdnFileHashes()` and `upload.reuploadCdnFile()` on the authorized origin path. It creates a separate auth-key-only sender for the CDN datacenter and sends `upload.getCdnFile()` through that sender. CDN senders use RSA keys from `help.getCdnConfig()`; miniproto does not import user authorization into a CDN datacenter.  
Each transfer caches its redirect and the hashes returned by the origin, including hashes returned during reupload. A CDN request can span several complete hash intervals, with at most three reupload authorizations per wire range. CDN data requests register the logical transfer with the shared download scheduler for the actual CDN DC, preserving its size class and priority. Each wire attempt reserves its requested bytes, including verifier overfetch, and releases the permit before retry or flood-wait sleep. Origin metadata and reupload requests keep their origin routing and permits.

CDN wire requests use 4 KiB alignment and stay within a single 1 MiB segment. A hash can cross a segment boundary. The verifier then assembles coverage from two requests, decrypts each at its correct offset and verifies the entire interval with the origin's SHA-256 before releasing the slice. An adjacent read can reuse one verified remainder of less than 1 MiB. This transient buffer is separate from the scheduler window.  
Direct `get_cdn_file_part()` calls require a positive limit through 1 MiB inside the block counter's range. For a larger range, use `iter_download()` or `download_media()`. Never accept partial hash coverage to fill a short read. The local fixtures exercise redirects, reuploads, split hashes and failures. A real edge route requires a file that Telegram actually redirects.

## Live Tests

The opt-in live check is `tests/integration/test_media_live.py`. It requires `MINIPROTO_INTEGRATION=1`, `MINIPROTO_REAL_INTEGRATION=1`, `MINIPROTO_API_ID`, `MINIPROTO_API_HASH`, `MINIPROTO_SESSION_KEY` and an existing `MINIPROTO_TEST_UPLOAD_FILE`. It reuses an encrypted phone session when one exists; otherwise it also requires `MINIPROTO_REAL_PHONE` and login-code entry enabled by `MINIPROTO_LIVE_PROMPT_CODE=1` in an interactive shell. If the account uses 2FA, provide `MINIPROTO_REAL_PASSWORD` or enter it interactively. `MINIPROTO_TEST_DOWNLOAD_PATH` is optional and defaults to `.tmp/miniproto-live-download.bin`. The test skips when external prerequisites are absent.  
Interactive login codes and 2FA passwords use hidden terminal input. If hidden input is unavailable, the prompt raises rather than falling back to echoed input. Environment-provided passwords retain their exact whitespace. The benchmark's HTTP form also masks code entry. Authorized POST bodies require one decimal `Content-Length` of at most 256 bytes, transfer encoding is rejected, and an absolute five-second read deadline is capped by the remaining prompt lifetime. Keep this transient prompt behind the access boundary described in the development guide.

## Scheduling and fairness

### What is being scheduled

Media requests are not controlled only by a count of coroutines. `MediaSchedulerRegistry` owns lazy schedulers keyed by `(data centre, direction)`, where direction is upload or download. A transfer opens a registration, then acquires a permit before a chunk request. Each permit charges the request rounded up to a 64 KiB unit and returns capacity exactly once when released.

The default `ClientConfig` byte budgets are 16 MiB per DC for downloads and 8 MiB per DC for uploads. Download schedulers also default to five active small transfers and two active large transfers. The scheduler classifies known transfers of at least 20 MiB and unknown-size transfers as large. These are local resource limits, not claims about Telegram's own throughput or rate limits.

### Fairness and priority

Within one scheduler, grants use deficit round robin across logical transfers. Foreground requests get priority. After eight foreground grants, the scheduler tries a background queue head first; it grants that request only when its deficit, byte budget and operation limit fit. If it cannot grant the background head, it tries foreground work. `MediaSchedulerSnapshot` reports queued bytes, active bytes, the scheduler's lifetime grant count and per-transfer grants for current registrations.

### Share one budget across clients

Independent DCs and directions keep their own budgets. To add an aggregate limit, create one [MediaBudget](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediabudget.md) and pass that object to every participating configuration. Include a distinct session for each client.

```python
from miniproto import ClientConfig, MediaBudget


def account_configs(api_id: int, api_hash: str) -> tuple[ClientConfig, ClientConfig]:
    budget = MediaBudget(8 * 1024 * 1024)
    return (
        ClientConfig(api_id, api_hash, session_path="first.session.sqlite", media_budget=budget),
        ClientConfig(api_id, api_hash, session_path="second.session.sqlite", media_budget=budget),
    )
```

Keep active participants on the same event loop. Their auxiliary bot sessions and CDN work share the ceiling too. A waiting request holds neither a partial byte reservation nor a transfer slot. `budget.active_bytes` and `budget.queued_bytes` expose charges rounded up to 64 KiB. Choose a cap at least as large as the largest rounded wire request, including aligned verification reads. An oversized request fails immediately. Tighter caps can trade throughput for predictable outstanding work.  
The limit excludes completed parts, output buffers, spools, disk I/O, caches and unrelated RPCs. Use a separate bound for application jobs and a separate range cache for each account.

### Keep the loop responsive

`ClientConfig.media_crypto_workers=None` selects bounded executor work for large native media envelopes on multicore hosts with parallel lanes. Single-lane work stays inline by default. `0` opts out, while a positive value sets a worker limit. Small packets stay inline. Measure CPU, throughput and interactive latency together before changing it. [These loopback measurements](https://edm115.github.io/miniproto/blog/parallel-media.md) explain the choice.

### Cancellation, migration and closure

Cancelling a queued acquire removes it; cancelling immediately after grant releases the just-granted capacity. Closing a transfer rejects new acquires and cancels still-pending work, while a live permit remains charged until its owner releases it. This prevents cancellation and shutdown from leaking scheduler capacity.

When Telegram redirects future work to another DC, a transfer can rebind. Pending future work moves to the new scheduler; already granted permits drain at the old binding. Schedulers are evicted only after complete drain and client disconnect closes the registry. Use `async with` for a permit whenever practical so exceptional control flow returns capacity.

<div align="center">

<img src="docs-site/src/assets/brand/mark.svg" width="96" height="96" alt="miniproto logo">

# `miniproto` changelog

</div>

## `v0.3.0` - Layer 238, update recovery and concurrent transfers

### Breaking changes

💥🧩 schema : Move from Telegram layer 234 to 238. Five wire IDs changed for `userFull`, `messages.sponsoredMessages`, `inputMessageReadMetric`, `updateChannelTooLong` and `channels.joinChannel()`. Regenerate custom bindings and rebuild saved raw bytes from their original data. Existing sessions remain usable.  
💥📦️ package : Source builds now require Rust 1.101 or newer. Rebuild the extension alongside the matching Python sources with `uv run maturin develop --release --locked`.  
💥🧩 schema : Generated classes load individually on first access. Use imports or attributes on `miniproto.raw.functions` and `miniproto.raw.types` instead of enumerating private shards or module dictionaries.  
💥🧩 schema : Use Python booleans for TL `Bool`, unsigned 32-bit values for `#`, integers for integer vectors and complete sets of fields for shared flags. Supply the element type to `encode_vector()` and `decode_vector()` for standalone vectors.  
💥🧩 schema : Nested objects and RPC results must match their declared types. Pass a request to a generic query wrapper and catch `UnknownConstructorError` to distinguish an unrecognized wire ID from a known but unexpected type.  
💥🔑 auth : A transport key alone no longer satisfies `Client.is_authorized()`. Check for a signed-in identity or validated imported login and use `get_me(refresh=True)` to confirm it with Telegram.  
💥🌐 transport : Bootstrap and imported routes can refresh automatically. Explicit custom endpoints stay pinned by default. Set `auto_refresh_dc_options=False` to disable discovery and keep each authorization key with its own DC.  
💥🌐 transport : Use `send()` for one-way service messages and mark typed API requests as content-related. Reserve `http_wait` for HTTP transports. Use a fresh frame codec for each connection and supply nonempty, word-aligned MTProto payloads.  
💥🌐 transport : Unsolicited sender waits end on disconnect. Code inspecting `PendingRequest` must replace `quick_ack_waiters` with the optional `quick_ack_waiter` and handle `initialization_ids=None` until the first initialization attempt.  
💥📨 messages : For an uncached bot recipient, pass a typed `Peer` or signed chat ID. Use `resolve_peer_photo_location()` for photo-only hashes. Omit `random_id` or pass a nonzero signed 64-bit integer.  
💥📨 messages : Omit text in `edit_message()` to preserve a caption or pass an empty string to clear it. Use raw history if you need service records and empty placeholders.  
💥📨 updates : New duplicate keys can deliver a previously seen event without PTS once on upgrade. Deduplicate application effects by stable IDs and reconcile critical work.  
💥📁 media : Known protected or expiring attachments can lose their portable file ID. Check `Media.protected` and `Media.file_id` before reuse and keep restricted playback in memory.  
💥📁 media : Finite downloads now fail on incomplete coverage even with a single request. Handle early EOF and use `iter_download()` for ranges larger than the 1 MiB limit on individual `get_cdn_file_part()` calls.  
💥📁 media : For low-level range caching and read-ahead, replace implicit caching with an explicit `DownloadRangeCache` and await `cache.clear()` at shutdown. High-level clients manage their own cache per login.  
💥📁 media : Plain `Client.invoke()` calls can now renew a rejected file reference within the existing retry budget. Forward the new `refresh_file_references` keyword in overrides or pass `False` if your application handles these errors.

### Performance improvements

⚡️ perf : read login and cursor state without materializing the full peer directory, reuse the peer index across updates and commit sparse changes while preserving full snapshots for custom storage  
⚡️ perf : process large encrypted media packets in bounded workers across active lanes on multicore hosts. Single-lane transfers stay inline by default. Set `ClientConfig.media_crypto_workers=0` to disable offloading.  
⚡️ perf : write completed ranges straight to their final offsets in a private staging file for fresh, known-size downloads. Publish only after verifying full coverage and keep iterators in order.  
⚡️ perf : refill upload slots as parts finish, batch short reads and let streamed producers send complete parts without waiting for EOF  
⚡️ perf : share foreign authorization per DC and key generation, prefer media-only routes and let small requests use a ready lane while another connects  
⚡️ perf : avoid extra connections for single-part transfers, preserve scheduler credit across differently sized requests and release shared permits during retry and flood waits  
⚡️ perf : defer raw class construction and codec imports, pack adjacent scalar fields, batch fixed-width vector reads and decode selected records directly into frozen Python objects in Rust  
⚡️ perf : reduce intermediate copies in native TL, encryption and framing code, buffer only incomplete frames and use vectored writes for eligible media packets  
⚡️ perf : select Rust for small AES-CTR operations and CBC encryption when available, prefer `cryptography` above 16 KiB when installed and retain native CBC decryption  
⚡️ perf : reuse decompressed updates and the anonymous CDN initializer, skip service decoding for known API reply IDs and release large reply buffers once their contents are consumed  
⚡️ perf : compress eligible text and batch requests from 256 bytes when gzip saves at least 10% of the boxed body. Set `TransportConfig.compress_requests=False` to opt out.

### Security fixes

🔒️ security : reject malformed RSA keys, repeated handshake response IDs, incomplete random input and invalid DH or SRP parameters before accepting a new authorization  
🔒️ security : report a single integrity failure for invalid encrypted packets and validate message direction, timestamps, sequence numbers and salt changes before updating session state  
🔒️ security : reject nested or malformed containers as a unit, cap each batch at 1,024 messages and limit service vectors to 8,192 message IDs  
🔒️ security : require canonical TL lengths, zero padding and valid UTF-8, bound vector counts by the remaining payload and reject executable requests in RPC results  
🔒️ security : validate proxy negotiation and web transport upgrades, verify TLS hostnames and keep proxy credentials and MTProxy secrets out of diagnostics  
🔒️ security : redact payment credentials, stream keys, web authorization data and sensitive file-reference lookups, and hide phone numbers, key material and file references from object representations  
🔒️ security : discard stale peer lookups, queued updates and account-specific caches across login changes. A delayed authorization error cannot erase a newer login.  
🔒️ security : isolate implicit media range caches by login and drain read-ahead tasks at shutdown so one client cannot receive another account's cached bytes  
🔒️ security : withhold portable IDs for protected and expiring media and prevent cache reuse and destination writes for restricted attachments, including those returned in short send replies  
🔒️ security : verify the file and source identity on renewal, revoke origins after edits or protection changes and require a one-use callback for sensitive lookups

### Bug fixes

🐛 fix : restart a rejected key exchange on a fresh connection, refresh expired two-step verification challenges and prevent cancelled or superseded phone logins from submitting stale codes  
🐛 fix : validate refreshed DC configuration before replacing working routes, share concurrent lookups and preserve the current route when a waiting caller cancels  
🐛 fix : enforce connect, read and write deadlines through handshakes and partial I/O, retire failed streams and preserve the order of queued packets, quick ACKs and transport errors at EOF  
🐛 fix : validate abridged length encodings and recover the actual MTProto payload boundaries in padded intermediate frames, including unencrypted handshake replies  
🐛 fix : preserve API sequence numbers through gzip to avoid Telegram error 35, keep dependency wrappers outside connection initialization and reinitialize after supported layer mismatches  
🐛 fix : correlate clock and salt corrections, state replies and resends with the original request. Preserve message IDs on retransmission and avoid replaying an unsafe call twice after a rejection.  
🐛 fix : fit pending acknowledgements into the available packet space without changing their order or deadlines, handle colliding quick ACKs in order and fire each callback at most once  
🐛 fix : stop reconnect loops when the retry budget expires, wake pending receivers on shutdown and expose Telegram's numeric transport error through `TransportError.code`  
🐛 fix : recover after raw intake loss, missing compact-message peers or 15 minutes of silence, keep distinct repeated actions and retain fresh events in partially replayed batches  
🐛 fix : reconcile account PTS, QTS, SEQ and channel PTS independently, seed missing channel positions from RPC results and resume paginated differences from the last committed page  
🐛 fix : apply updates embedded in RPC replies once, filter signed-out traffic and send requested Gateway delivery notifications only after commit  
🐛 fix : preserve full access hashes and active aliases across minimal peer updates, refresh changed group membership and use the correct linked chat for direct-message links  
🐛 fix : route business calls to the advertised DC, share missing connection lookups and preserve newer connection updates when an older lookup completes  
🐛 fix : distinguish scheduled, edited and quick-reply message IDs, prefer returned text and entities and avoid guessing between ambiguous send results  
🐛 fix : correct UTF-16 formatting offsets around whitespace and preserve quoted replies, topic information and explicit draft clearing  
🐛 fix : verify complete ordinary and CDN hash intervals across wire boundaries before caching or yielding bytes, reuse verified remainders and return to the origin when a CDN token expires  
🐛 fix : keep bot downloads on the origin, route web files through the configured web-file DC and handle group-call segment readiness separately from ordinary file flood waits  
🐛 fix : renew only the rejected attachment in a plain request, including numbered album errors, without changing siblings or random IDs. Ambiguous selections, paid delivery, wrapped calls and `retry=False` skip automatic repair.  
🐛 fix : honor account-specific upload limits and restore a missing part from an unchanged, replayable source while keeping the original upload and send IDs  
🐛 fix : join active reads, writes and part saves on failure or cancellation, handle partial writes and preserve the original error if cleanup also fails  
🐛 fix : use standard asyncio in debug mode through uvloop 0.24.0 after reproducing the [async generator finalization crash](https://github.com/MagicStack/uvloop/issues/715) on Python 3.14

### Documentation

📝 docs : redesign the documentation site with an animated layer diagram (like Vite) and an [interactive checklist bot tutorial](https://miniproto.edm115.dev/tutorial/) covering setup, storage, testing and deployment  
📝 docs : publish [Inside miniproto](https://miniproto.edm115.dev/blog/), a blog with implementation notes, cross-library comparisons, topic filters, adjacent articles and RSS  
📝 docs : serve each page as Markdown, support `Accept: text/markdown` in development, preview and NGINX, and generate ordered `llms.txt`, `llms-full.txt`, sitemap and robots files  
📝 docs : generate a social card per page on the primary site, use one shared card on the GitHub Pages backup and use the local origin for development and preview links  
📝 docs : add [interactive benchmarks](https://miniproto.edm115.dev/benchmarks/) for 89,000 messages in four Python clients, replay and codecs across eleven libraries, encrypted transfers, storage and live Telegram calls, with a downloadable ZIP generated from the [benchmark source](examples/benchmarks/)  
📝 examples : add [standalone demos](examples/README.md) for Saved Messages link export, release announcements, a private status bot and a resumable single-chat media archive  
📝 docs : share one mobile menu, open the active sidebar branch, group Python exports by topic and link expandable Python, Rust and Telegram indexes to their own pages  
📝 docs : refresh the generated references, improve narrow tables and document [peer resolution](https://miniproto.edm115.dev/guides/peers/), [protocol coverage](https://miniproto.edm115.dev/concepts/protocol-coverage/) and [migration steps](https://miniproto.edm115.dev/project/migration/)

### Tooling & Other changes

✨ feat : add 35 constructors and 28 methods for feeds, bot profile widgets, channel news, SIM binding, VoIP models, gifts and wallet staking, including `for_news` on `channels.joinChannel()`  
✨ feat : support full TCP framing with CRC32 in Python and Rust, direct transport obfuscation and MTProxy with standard or `dd` secrets. Full TCP requires unobfuscated TCP without quick ACKs.  
✨ feat : install `miniproto[web]` for HTTP(S) with a dedicated long poll and binary WS(S) over an obfuscated stream. The standard installation keeps TCP as the default.  
✨ feat : add `Client.begin_phone_login()` for code resend, cancellation, email verification and registration with explicit consent, and `Client.sign_in_qr()` for rotating QR tokens and DC migration  
✨ feat : prepare two-step password changes with `compute_password_settings()` and use `Client.log_out()` to end an authorization while retaining future login tokens. Use `disconnect()` to keep the login.  
✨ feat : bind and renew memory-only temporary keys for non-CDN sessions with `perfect_forward_secrecy=True` and `temporary_key_lifetime`, also enabling them when Telegram requires parallel main sessions  
✨ feat : add `Client.refresh_dc_options()` for manual discovery and `Client.get_business_connection()` for bot connection details  
✨ feat : support MTProto message copies, state and resend queries, server pings, future salts and session or key destruction replies. A cancelled or timed-out RPC can request a best-effort answer drop.  
✨ feat : expose `Peer.from_message` for minimal users and channels, resolve missing numeric peers from user dialogs and track Premium status on `User` and `UserIdentity`  
✨ feat : page through concrete messages with `Client.iter_history()`, preserve rich messages and support repeating schedules on sends and edits  
✨ feat : use `streaming=True` to upload documents of unknown length without spooling. Streaming uses fixed-size big-file parts and skips missing-part repair.  
✨ feat : download Telegram web files and individual group-call segments and share a `MediaBudget` across clients, DCs and transfer directions on one event loop  
✨ feat : renew observed references from eligible messages, shortcuts, stories, profiles and collections. Use `Client.file_reference_refresher()` for a specific webpage, admin event, Stars transaction or accessible paid attachment.  
📦️ build : install `cryptography` 51.0.1 on Windows ARM64 too, keep the bundled Rust backend on Intel macOS and update uvloop, maturin, Rust dependencies and the documentation toolchain  
📦️ build : include the five standalone Python examples in the source distribution and keep the comparison clients in separate environments under `.tmp/` with `uv run poe bench-clients`  
👷 ci : pin TDLib's schema and `Version.h` to the same revision, record Telegram Desktop drift and enforce structural agreement when layers match  
👷 ci : refresh wheel images and build tools, validate the `web` extra separately and check clean wheel and source installations without importing optional web dependencies  
🧪 test : exercise required and populated TL fields across the pinned schema, check Python and Rust parity and cover encrypted transports, update recovery, file renewal and the runnable examples  
🧪 test : add delivery and session storage measurements to CI summaries and offline release checks, compare transfer workers with `bench-media-envelopes` and measure foreground latency with `bench-media-scheduler --lanes 2`  
🧪 test : add loopback framing and TL dispatch breakdowns. The local [TL release check](https://miniproto.edm115.dev/blog/codec/) now runs 192 iterations over 15 rounds at 64 KiB. That workload met the 1.5× target on arm64 and the separate 256 KiB workload fell short.

## `v0.2.0` - Runtime, packaging and documentation

### Breaking changes

💥🧩 schema : Generated raw objects use slots throughout their inheritance hierarchy. Store application-specific attributes separately.  
💥📨 updates : Full queues now drop the oldest event by default. Select `update_queue_overflow="raise"` for the previous fail-fast behavior or `"wait"` to apply backpressure.  
💥🗃️ session : SQLite upgrades old encrypted sessions on write. Keep a backup before opening a session that an older client must also read.  
💥📦️ package : Move the 19 checkout-only commands from wheel console scripts to Poe tasks. After `uv sync --group docs`, replace `uv run miniproto-<task>` with `uv run poe <task>`.  
💥📦️ package : Move the `dev` and `docs` extras to checkout dependency groups. Use `uv sync --group docs` to install both groups.  
💥📊 bench : report scheduler permit throughput in permits per second in the v2 benchmark output

### Performance improvements

⚡️ perf : write multi-session download ranges directly into one staging file and atomically replace path destinations after every worker finishes  
⚡️ perf : load public Python modules and generated RPC exceptions on demand & classify RPC errors without importing the full raw error catalog  
⚡️ perf : track the smallest retained incoming message ID with a heap, avoiding full replay-history scans on every packet  
⚡️ perf : move protected session-string key derivation and expensive authentication checks off the event loop  
⚡️ perf : decode fixed-width TL fields directly from byte buffers, pack adjacent scalar fields together & batch native AES-CTR and CBC decryption blocks  
⚡️ perf : start downloads immediately, issue a single legal tail request when possible & verify complete file hash intervals from bytes already received  
⚡️ perf : cache CDN redirects and hash ranges for a transfer, batch verified reads and share one background scheduler registration across overlapping prefetches  
⚡️ perf : reduce session snapshot conversions and batch queued peer and cursor updates before delivering events

### Security fixes

🔒️ security : pass live benchmark workflow inputs through the environment, validate numeric inputs and scope Telegram credentials to the steps that consume them  
🔒️ security : encrypt new SQLite session data with per-database key material, validate historical domain data during migration and strengthen the cost of newly protected session strings  
🔒️ security : exclude financial cancellations, credential issuance and view-counter increments from automatic transport replay  
🔒️ security : reject mismatched MTProto auth key IDs before decryption and require a 32-byte key and 12-byte nonce for AES-256-GCM on both backends  
🔒️ security : redact credentials in quoted diagnostics, proxy URLs, session strings and nested containers, including protocol validation error messages

### Bug fixes

🐛 fix : classify numeric RPC errors such as `FILE_REFERENCE_3_EXPIRED` and expose their values, including the account deletion confirmation delay  
🐛 fix : serialize main-session DC migration, follow statistics redirects on a separately authorized sender & keep file downloads on the target media DC without moving the account  
🐛 fix : preserve method names and flood-wait keys for RPCs with a text query, initialize each new connection and apply the time offset learned during key exchange  
🐛 fix : derive transport quick acknowledgements from the MTProto message-key hash and serialize concurrent access to the native framing state  
🐛 fix : encode bare TL vectors correctly in DC configuration replies, consume typed vector results and reject lengths that cannot be represented by the TL bytes format  
🐛 fix : catch up authorized sessions on startup, initialize previously unseen channel counters & preserve message entities and media during update delivery  
🐛 fix : Preserve an existing download destination when a transfer fails, including resumes whose requested limit falls inside its existing tail. Concurrent rollback now cleans up only its own staging file.  
🐛 fix : distinguish Telegram Passport password errors from login 2FA and preserve typed RPC exceptions across copy and pickle  
🐛 fix : preserve message IDs and sequence numbers on explicit resends, restore rejected ACK batches & let the read watchdog expire while outgoing pings continue  
🐛 fix : retain progressive photo sizes and empty file references in file IDs & refresh expired references when downloading normalized message media  
🐛 fix : join upload reads before closing handles, flush caller-owned multi-session destinations & isolate shared hash and reference lookups from individual waiter cancellation  
🐛 fix : keep newer peer metadata when stale observations arrive and correlate scheduled sends with Telegram's returned message ID  
🐛 fix : retain session domains and per-domain revisions when saving a loaded record, handle historical flat auth keys at startup & retry interrupted update recovery while the account is idle

### Documentation

📝 docs : adopt the released connected-grid mark, retire the icon concepts and generate a social card that stays current across schema updates  
📝 docs : consolidate overlapping guides, repair nested 404 navigation and generated reference links & keep schema compatibility and provenance in their dedicated references

### Tooling & Other changes

📦️ build : use Rust's default unwind behavior so PyO3 can translate a panic at the Python boundary, remove the unused async feature and redundant incremental release setting  
👷 ci : run one Linux benchmark smoke job on ready PRs, reserve the full matrix for pushes and manual runs & limit documentation deployment to `master`  
🧪 test : compare crypto backends on identical inputs, time framing with variable padding, exercise populated TL requests and measure replay processing at several window sizes  
🧪 test : add an opt-in sign-in and identity check for reserved Telegram test accounts

## `v0.1.1` - Telegram Layer 234 and release tooling

### Breaking changes

💥🧩 schema : Move the raw Telegram API from Layer 230 to Layer 234 and update wire IDs or field layouts for `channel`, `draftMessage`, `inputReplyToMessage`, `channels.toggleForum`, `messages.acceptUrlAuth`, `messages.getForumTopics` and `payments.getStarGiftWithdrawalUrl`. Regenerate any independent TL bindings and review calls that construct these raw objects directly.  
💥📦️ package : require Rust 1.100 or later to build the Rust extension from source

### Features

✨ feat : add 53 Telegram constructors and 29 RPC methods and regenerate the Python bindings, Rust fast-path metadata and Telegram reference  
✨ feat : support standard and free-threaded CPython 3.15 on all eight native wheel targets

### Tooling & Other changes

📦️ build : refresh Python, Rust and docs-site dependencies and lockfiles, upgrade to pnpm 12  
📦️ build : use the bundled Rust crypto backend on Intel macOS after `cryptography` dropped support for that platform  
👷 ci : add Markdown job summaries with upstream schema diffs, release distributions and benchmark results alongside the machine-readable artifacts  
👷 ci : refresh GitHub Actions dependencies and set up Node.js and pnpm together with `pnpm/setup` for the docs build

## `v0.1.0` - First Alpha release

> [!IMPORTANT]  
> This first public Alpha covers async authorization, encrypted sessions, the Layer 230 raw API, updates, peer and message helpers, media transfers and asyncio transports. The API and operational defaults may change before stability, without a compatibility guarantee. Do not use in production.

### Breaking changes

💥🔐 feat/security : durable `Client` sessions use encrypted SQLite by default and require constructor key material or `MINIPROTO_SESSION_KEY`, explicitly choose `InMemorySessionStorage()` for ephemeral state  
💥♻️ refactor : custom session backends must implement atomic `mutate()` and domain-revision semantics rather than an unlocked `load()`/`save()` read-modify-write cycle  
💥⚙️ config : `session_storage` takes precedence over `session_path`, pending RPC capacity is a positive bounded client setting and each account or deployment must use its own durable session path  
💥📦️ package : Python 3.13+ is required, normal CPython 3.13/3.14 and free-threaded 3.14t are supported, while CPython 3.13t and ARMv7 are intentionally outside this line  
💥🏗️ architecture : `miniproto` owns the protocol SDK while routers, filters, middleware, plugins, conversations, commands and broad application-framework ergonomics belong to the future `mpgram` package  
💥🧩 schema : Layer 230 removes `InputPasskeyCredentialFirebasePNV` and changes verification descriptions in `BotVerification`, `BotVerifierSettings` and `BotsSetCustomVerification` from strings to `TextWithEntities`  
💥🛡️ validation : reject zero-width `Vector<true>` elements, malformed schema names and optional flag indexes outside 0–31, while supporting valid bit-31 flags  
💥📨 updates : callback-only delivery no longer retains iterator history, start an iterator before events that must reach both consumers and close it explicitly when finished  
💥🗃️ peers : persist per-username observation times, older records re-resolve username aliases once without changing numeric-ID or access-hash lookup

### Features

✨ feat : provide an async-first `Client` with serialized connect/disconnect, async-context-manager ownership, explicit timeouts/retries, datacenter migration and no import-time asyncio policy mutation  
✨ feat : authorize phone accounts with code and optional 2FA callbacks, authorize bots with bearer tokens, persist normalized identity and expose local-state `is_authorized()` plus network identity refresh through `get_me(refresh=True)`  
✨ feat : generate the complete Telegram Layer 230 raw function/type surface from pinned TDLib structure validated against Telegram Desktop, with lazy facades, shards, registries, typed stubs and source provenance  
✨ feat : invoke generated requests through result-type validation, initialization envelopes, retry-safety classification, method-level flood-wait caching, migration recovery and typed RPC errors  
✨ feat : expose normalized peers and messages with indexed peer resolution, username/phone/numeric lookup, access-hash persistence, `send_message()`, `edit_message()` and `delete_messages()`  
✨ feat : persist update cursors, recover global and channel gaps, deduplicate updates with channel-aware keys, dispatch pushed sender updates, expose ordered `iter_updates()` and support bounded queue overflow policies  
✨ feat : upload paths, bytes, streams, sync iterables and async iterables with Telegram part limits, dedicated media lanes, progress reporting, file IDs and the thin `send_file()` path  
✨ feat : download to memory, paths or caller-owned destinations with ordered concurrent parts, ranges, resume, streaming `iter_download()`, read-ahead cache, adaptive sizing, reference refresh and cancellation cleanup  
✨ feat : support mandatory CDN redirect/decryption/hash verification and optional ordinary `upload.getFileHashes` verification before bytes reach the caller or destination  
✨ feat : coordinate simultaneous uploads and downloads through shared byte-weighted schedulers keyed by datacenter and direction with bounded fairness, transfer priorities and Telegram small/large-operation limits  
✨ feat : optionally shard complete known-size bot downloads across reusable sibling sessions while retaining a safe one-session fallback for unsupported accounts, storage, ranges and unknown sizes  
✨ feat : request transport quick acknowledgements per call and deliver bounded `QuickAckReceipt` callbacks without confusing packet acceptance with RPC completion  
✨ feat : export/import native, Telethon v1 and Pyrogram session strings with strict format validation, explicit replacement/mismatch controls and update-state bootstrap metadata for lossy foreign formats  
✨ feat : support abridged, intermediate and padded-intermediate TCP transports, HTTP CONNECT and SOCKS5 proxies, socket tuning, bounded frame reads, reconnect, salts, acknowledgements, containers, gzip and keepalive  
✨ feat : expose local observability events, metrics, memory/loop-lag probes, secret-safe representations, structured benchmark reports and stable failure context without payload disclosure  
✨ feat : expose `Client.wait_for_updates()` to observe the current update drainer's failure or normal shutdown without cancelling processing when its waiter is cancelled

### Performance improvements

⚡️ perf : bundle Rust/PyO3 acceleration for crypto, MTProto envelopes, transport framing, TL primitives, generated hot constructors, hashing, factorization and protected-session operations  
⚡️ perf : Select native capabilities independently and retain output/validation parity with Python or `cryptography` implementations where their dependencies are available. AES/Scrypt fallback requires `cryptography`, which is excluded from Windows ARM64 base dependencies.  
⚡️ perf : use a stateful Rust frame pump for fragmented/coalesced TCP input and generated Rust fast paths for a reviewed Layer 230 constructor set while leaving unsupported shapes on the canonical codec  
⚡️ perf : keep peer resolution warm through revision-aware indexes and incremental reconciliation rather than rescanning or copying the canonical peer collection on every lookup  
⚡️ perf : provide nine non-live benchmark families covering imports, runtime acceptance, media scheduling, native/fallback crypto, protected sessions, runtime paths, TL fast paths, transport framing and lazy raw-codec behavior  
⚡️ perf : provide resumable benchmark matrices, loop-lag and resource probes and separately guarded live media measurements without turning host-specific speedups into universal gates  
⚡️ perf : reuse prevalidated container and gzip bodies instead of decoding them twice and release the GIL while hashing large quick-ack packets  
⚡️ perf : decode native primitive vectors without copying the whole message per vector, validate container replay floors incrementally and batch numeric-lowest receive-history eviction  
⚡️ perf : measure Markdown entity offsets from each newly rendered fragment instead of repeatedly encoding the full prefix  
⚡️ perf : validate bounded hash batches against sorted neighboring intervals, retain fixed-size range-cache key digests and cap completed cache entries separately from payload bytes

### Security fixes

🔒️ security : fail closed on malformed or unauthenticated encrypted envelopes, unsafe DH/SRP parameters, stale/unknown protocol correlations, oversized payloads and bounded-decoder violations  
🔒️ security : encrypt durable session domains, authenticate stored envelopes, isolate atomic domain writes, omit credential-bearing fields from ordinary representations and redact recognized secret keys from diagnostics  
🔒️ security : protect optional native session strings with Scrypt plus AES-256-GCM while clearly labeling unprotected native and third-party formats as bearer encodings  
🔒️ security : keep live Telegram tests, session provisioning, large transfer benchmarks and credentialed release extensions behind explicit environment gates and separate automation  
🔒️ security : preserve ambiguous non-idempotent RPC outcomes as `AmbiguousRpcResult` instead of silently replaying writes that may already have executed  
🔒️ security : validate authorization-handshake nonce echoes and DH confirmation hashes, retry valid `dh_gen_retry` responses with fresh private exponents and bound gzip expansion and wrapper nesting before TL decoding  
🔒️ security : bind encrypted session rows to their logical domains, create durable SQLite session files with private POSIX permissions, redact token-suffixed fields and keep CDN tokens and encryption material out of ordinary representations  
🔒️ security : bound handshake `pq` width and factorization work, select trusted RSA keys before factoring and move the factor search off the event loop  
🔒️ security : verify TLS to HTTPS proxies before CONNECT credentials, share a cumulative gzip expansion allowance across each receive tree and bound compressed bytes, members and container descendants before allocation  
🔒️ security : validate custom schema identifiers and alias collisions before writing Python output, constrain optional flags and encode reviewed manifest names as Rust literals  
🔒️ security : confine benchmark-derived download paths, hide terminal login codes and 2FA passwords, fail closed when hidden input is unavailable and redact recovery/email codes plus configured benchmark peers  
🔒️ security : require one bounded decimal HTTP prompt body length, reject ambiguous transfer framing and enforce an absolute read deadline with active-body cleanup

### Bug fixes

🐛 fix : retain pending-request capacity across retries and aliases, reserve slots before the first await and release exactly once at the public request boundary  
🐛 fix : prevalidate complete encrypted containers before mutating sender state so one invalid message cannot partially commit acknowledgements, salts, time or results  
🐛 fix : keep media completion exact across out-of-order parts, short responses, failed writers, resumed-path rollback, early iterator close, task cancellation and auxiliary-session cleanup  
🐛 fix : separate generic flood pacing, premium-flood contraction, transient retry budgets, shared byte permits and per-transfer fixed slots so one delayed request does not leak scheduler capacity  
🐛 fix : keep debug-mode event-loop cleanup on the stdlib loop for affected uvloop/winloop releases while retaining optimized loops for ordinary runs  
🐛 fix : normalize free-threaded/native module initialization, GIL-disabled verification, CLI resolution, wheel dependency installation and Python DLL discovery across supported CI and wheel environments  
🐛 fix : accept both valid server message-ID classes, retain piggyback-container aliases, fail pending RPCs on fatal validation, bound acknowledgement history and correlate public raw Pong requests by both request and ping IDs  
🐛 fix : establish and import target-datacenter authorization before retrying account migrations while keeping non-idempotent authorization RPCs ineligible for ambiguous transport replay  
🐛 fix : route CDN retrieval to the redirected CDN datacenter while keeping hash and reupload RPCs on the origin, derive AES-CTR counters from the documented IV prefix and fetch complete hash intervals before returning precise slices  
🐛 fix : recover global PTS/QTS/sequence and channel-too-long gaps without advancing unrecoverable channels and let authoritative peer updates clear stale aliases while ignoring inactive usernames  
🐛 fix : enforce Telegram upload-part divisors, strictly bound local file IDs, assemble multi-session paths atomically, refresh file references during cached hash verification and recreate closed auxiliary in-memory sessions  
🐛 fix : bracket IPv6 HTTP CONNECT authorities, clean up failed post-connect transports, preserve server RPC codes in generated fallback errors and classify only pacing-specific wait errors as flood waits
🐛 fix : default omitted PTS counts to zero, preserve QTS's implicit count of one, advance PTS/QTS cursors with count-aware checks and include channel identity in update duplicate keys  
🐛 fix : suppress accepted authenticated retransmissions while continuing fresh container siblings and answer message-state requests from bounded receive history  
🐛 fix : enforce configured gzip output/depth bounds before RPC results commit and keep malformed inbound framing fatal while recovering ordinary I/O failures  
🐛 fix : encode signed media-only DC IDs  
🐛 fix : join owned part-task cancellation on public iterator close, reject short destination writes and redact recognized metric attributes before synchronous sink delivery  
🐛 fix : close owned upload spools on setup failure or cancellation, fill parts across short reads and reject premature EOF instead of reporting unsent bytes as uploaded  
🐛 fix : settle download writers, part tasks, multi-session workers and running assembly before destination rollback or temporary-file cleanup, preserve the original failure through secondary progress errors and repeated cancellation  
🐛 fix : select all guarded live integration tests in the release check and verify the built pytest command through offline collection  
🐛 fix : invalidate only the rejected DC/domain authorization key, preserve concurrent replacement credentials, activate migrated DC/key/salt state atomically after target authorization and reject mismatched stored DC/key reconstruction  
🐛 fix : drain old account senders, cached keys, delayed salts and update state before session replacement, preserve subscriber objects and reject disconnected media setup  
🐛 fix : pin attachment identity through reference renewal and multi-session assembly, derive automatic cache keys from the effective raw location and grow destination files only as chunks arrive  
🐛 fix : bound unknown-length upload spooling before disk writes, reject unknown DCs before pool allocation and charge CDN wire attempts to the actual destination's shared scheduler  
🐛 fix : preserve full-entity alias removal and active secondary usernames through update persistence, prevent stale cursor snapshots from undoing fresh RPC corrections and age each username independently of unrelated metadata  
🐛 fix : retain an admitted full peer when a concurrent partial first insertion occurs during update recovery, preserve newer full observations and carry their authority through later partial merges

### Documentation

📝 docs : ship an Astro Starlight documentation site with a bespoke Packet Loom theme, secure onboarding, task guides, concepts, recipes, FAQ, project operations and portable static deployment instructions  
📝 docs : generate and commit searchable Python reference pages with Griffe/griffe2md, Rust pages from nightly rustdoc JSON/cargo-docs-md and an in-house categorized Telegram raw reference  
📝 docs : document every maintained Python and Rust declaration and every explicit argument, including lifecycle, ownership, cancellation, security, side effects, errors and native/fallback boundaries where relevant  
📝 docs : expose Pagefind full-text search and facets for language, kind, namespace, module/crate, layer, aliases and Python-visible Rust bindings without requiring a hosted search service  
📝 docs : specify separate cache ownership for account isolation, local decoder/hash/cache limits, callback/iterator lifetime, session replacement and trusted documentation/workflow input boundaries

### Testing

✅ tests : cover protocol vectors, auth, sessions, storage concurrency, RPC behavior, transports, updates, peers, messages, media, native/fallback parity, generated schemas, benchmarks, docs generation and static-site behavior  
✅ tests : keep live Telegram, stress and large compatibility workloads explicitly opt-in while deterministic fake-server tests exercise reconnect, migration, flood, update and transfer behavior offline  
✅ tests : verify maintained documentation completeness statically without importing `miniproto` and reject stale, duplicated, malformed or nondeterministic generated reference pages  
✅ tests : add offline security regressions with bounded operation/allocation checks, authenticated synthetic packets, socket framing tests and cancellation barriers, retain legacy portable-session import vectors and compare reconnect deadlines without elapsed-time rounding

### Tooling & Other changes

👷 ci : derive GitHub release titles and notes from the newest level-two changelog section, with dispatch options to retain the draft or publish a prerelease instead of Latest  
📦️ build : refresh Python and frontend tooling plus their lockfiles, upgrade PyO3 to 0.30.1 and revalidate the Layer 230 schema sources while retaining TypeScript 6, pnpm 11 and Node 26  
🐛 fix : report upstream schema provenance-only drift without failing CI, while retaining failures for changed schema inputs, layer metadata and RPC error data  
👷 ci : run Python 3.13/3.14 quality and tests, genuine GIL-disabled CPython 3.14t acceptance, stable Rust checks, schema freshness, all non-live benchmark families, source distributions and strict docs generation/build/search acceptance  
👷 ci : isolate authoritative release construction in a dispatch-only workflow that builds the 24-lane Linux glibc/musl, Windows and macOS wheel matrix plus one Python sdist and one Cargo source package, then attests every distribution  
👷 ci : publish only a run-ID-selected, checksum- and attestation-verified candidate through isolated PyPI/crates.io OIDC jobs before making the fully populated GitHub release public and immutable  
👷 ci : make a partially accepted PyPI batch safely resumable by verifying every published candidate against PyPI metadata and downloaded bytes, rejecting unexpected files and uploading only missing distributions  
👷 ci : build the static documentation once, validate its routes/links/search/branding, retain the exact artifact and deploy those same bytes to GitHub Pages only from a trusted branch  
📦️ build : package Python sources, generated raw bindings, typing metadata, installed tool entry points and the private Rust extension through Maturin with declared crypto and platform event-loop dependencies  
📦️ build : provide a non-mutating release checker that records environment, quality, benchmark, wheel/sdist, clean-install, script-help, native-import and artifact-hash evidence without publishing or tagging  
📦️ build : emit a deterministic `SHA256SUMS` and provenance manifest only for the exact 24-wheel, one-sdist, one-crate release set with matching embedded `0.1.0` metadata and platform coverage  
🔨🧑‍💻 scripts, dev : expose every operational Python CLI through `[project.scripts]` with side-effect-free `--help`, including schema, docs, release-artifact verification, aggregate release checks, benchmark, profiling and session-provisioning commands  
🔨🧑‍💻 scripts, dev : pin and reconcile independent Telegram schema/prose/error inputs, emit source-difference evidence and provide offline generation plus network-dependent upstream freshness checks  
🔨🧑‍💻 scripts, dev : keep formatting, linting, type checking, Rust verification, docs generation, benchmark smoke, artifact inspection and clean-import diagnostics available as focused commands as well as aggregate gates

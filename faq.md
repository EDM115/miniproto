# Frequently asked questions

Source: https://edm115.github.io/miniproto/faq/

## Getting connected

### Can I try miniproto without an API ID?

Yes. [Run the offline bot](https://edm115.github.io/miniproto/tutorial/run-locally.md) to create a database, encode an inline keyboard and export a checklist. You can also construct and serialize [raw requests](https://edm115.github.io/miniproto/start/raw-api.md) locally. Connecting to Telegram requires application credentials.

### Why do I need an API hash if I already have a bot token?

The application credentials identify the software using Telegram's MTProto API. The bot token identifies the account signing into that software. An HTTP Bot API application has a different login path. See [MTProto and the Bot API](https://edm115.github.io/miniproto/concepts/mtproto-and-bot-api.md). Never paste any of these values into a public issue.

### Can I log in by scanning a QR code?

Yes, if you have a signed-in device that can approve the login. [sign_in_qr](https://edm115.github.io/miniproto/start/authentication.md#approve-a-qr-code) calls your display function with a private login URL and expiry. Render it locally and replace the old image when the token rotates. Telegram can still request a two-step password.

### Why is is_authorized false after a successful raw request?

A connection can have an encryption key and call `help.getConfig()` before an account signs in. `is_authorized()` requires account login state as well. If a previously signed-in account now fails, check the session path, the environment and any explicit logout or revocation before attempting another login.

### How do I switch off the bot without logging out?

Interrupt the program and let the client context exit. This closes the session storage and releases its connections. To run again, open a fresh client using the same path and key. Use `log_out()` only when you intend to end the Telegram authorization.

### Can I copy a session to a second machine?

Treat a session as a credential. Shut down the old owner before migrating, protect the copy and move the key separately. Never let independent processes actively reuse the same authorization. [Session strings](https://edm115.github.io/miniproto/guides/session-security.md#portable-session-strings) have different compatibility and confidentiality properties. A checksummed string is still a bearer credential.

## Messages and updates

### I know the user's ID. Why does peer resolution fail?

A username, a raw ID and a complete address are different things. For a bot replying in a private conversation, use `message.peer` or `Peer(id=user_id, kind="user")`. A user account generally needs an access hash or a containing message. Telegram still decides who may send. Read [resolving peers](https://edm115.github.io/miniproto/guides/peers.md).

### Can a bot read the last 100 messages to recover a missing command?

Telegram's [messages.getHistory()](https://core.telegram.org/method/messages.getHistory) is a user method. Do not design a bot around a history scan. Record the work you need while processing updates, make repeated commands harmless and provide a way to confirm or resubmit missing work. The [checklist restart exercise](https://edm115.github.io/miniproto/tutorial/testing.md) shows the difference.

### Why did a handler run twice or miss an event?

A delivery can repeat after recovery. A process can also stop after saving the Telegram cursor and before your handler finishes. Queue policy adds another failure mode. Look at [update delivery](https://edm115.github.io/miniproto/guides/updates.md) before choosing a larger queue. For a private bot command, the bot ID, private peer ID and message ID form a useful application key.

### Can two iterators subscribe to every event?

Two active iterators compete for one queue. Register separate handlers or implement application-owned fan-out if multiple readers each need a copy. A matching handler runs in sequence, so keep its work bounded. When using an iterator, close it on early exit and cancel any pending read at shutdown.

### Does a quick ACK mean a message was sent?

It confirms receipt of the encrypted packet. Await the RPC for the method's outcome. If an unsafe write has an uncertain result, [reconcile it](https://edm115.github.io/miniproto/concepts/transport-reliability.md) before deciding whether to repeat it.

### Why does an emoji move my formatting?

Telegram message entities use UTF-16 code units. A character outside the basic multilingual plane occupies two units. Calculate an offset from the encoded prefix with `len(prefix.encode("utf-16-le")) // 2`. Test with emoji before and inside the formatted span.

## Files and performance

### My file ID worked yesterday. Why has it expired?

The identifier includes a reference Telegram can invalidate. miniproto can retry a matching read through supported origins observed during this login. Keep the original message or another authorized way to obtain fresh metadata. An attachment replaced in an edit has a different identity. See [renewing file references](https://edm115.github.io/miniproto/guides/media.md#renew-an-expired-reference).

### Can I resume a partial download without verifying the prefix?

`resume=True` trusts the bytes already on disk. Check that they belong to the same file and retain any application digest you need. For a fresh path, the library can stage and atomically publish a verified result. CDN bytes always require hash verification. Plain-file verification is opt-in.

### Will more connections always make a transfer faster?

No. A single lane on a fast local path can finish sooner without a worker handoff. Parallel lanes can help when requests overlap and the host has CPU to spare. Extra concurrency can also increase memory use and rate limiting. Compare [throughput and small-RPC latency](https://edm115.github.io/miniproto/blog/parallel-media.md) on your own workload.

### Does a shared 8 MiB budget cap my process at 8 MiB?

It caps the rounded charges of active transfers sharing that budget. File buffers, caches, verified data, Python objects, application jobs and the runtime need additional space. See [shared scheduler accounting](https://edm115.github.io/miniproto/guides/media.md#scheduling-and-fairness).

### What should I do about FloodWait?

Respect `error.seconds`. For ordinary RPCs, automatic sleeping is off by default. You can allow short waits with `flood_sleep_threshold`. Upload and download parts have their own bounded retry budgets. Increasing concurrency is unlikely to help a throttled account. Read [method flood policy](https://edm115.github.io/miniproto/concepts/floodwait.md).

## Compatibility

### Why do the generated names differ from an example on core.telegram.org?

The installed client and the example can target different layers. Check the [pinned layer and provenance](https://edm115.github.io/miniproto/reference/telegram.md#provenance), then look up the exact Python binding in the generated reference. An ID from another layer can encode an incompatible field order.

### Does a Rust wheel mean every operation runs in Rust?

Dispatch is per capability and workload. Python handles the public objects and application-facing orchestration. Some small operations are cheaper through standard Python facilities. Validation failures stay failures regardless of backend. See [native diagnosis](https://edm115.github.io/miniproto/guides/native-extension.md) and [the TL benchmark](https://edm115.github.io/miniproto/blog/codec.md).

### Which platforms does the package target?

The wheel matrix targets CPython 3.13–3.15 and free-threaded 3.14t and 3.15t on supported Linux, macOS and Windows systems. Check [available files](https://pypi.org/project/miniproto/#files) for your exact CPU, platform and Python ABI. CPython 3.13t is outside the supported set.

### Is the library stable enough for production?

miniproto is in alpha. The API and operational defaults can change. Pin a version, test your recovery plan and check [protocol coverage](https://edm115.github.io/miniproto/concepts/protocol-coverage.md) and [migration notes](https://edm115.github.io/miniproto/project/migration.md) before upgrading. For deployment considerations see [production operation](https://edm115.github.io/miniproto/guides/production-operation.md).

### Where does mpgram fit?

miniproto supplies the protocol client and a small set of helpers. The planned `mpgram` layer focuses on application features such as routers, filters and middleware. You can implement a complete bot today using miniproto's handlers and [the raw API](https://edm115.github.io/miniproto/concepts/raw-api.md).

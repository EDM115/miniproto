# Reproduce the miniproto benchmarks

Use this source kit with the miniproto checkout that supplied it. The comparison uses the checkout's generated bindings, the encrypted loopback server and the session benchmark. The kit contains the client adapters, wire fixture builders, timed workloads and chart exporter. It ships no client packages, credentials, recorded chats or machine-specific binaries.

## Start with the Python clients

With CPython 3.14, uv and Rust installed, run these commands from the miniproto checkout root. The Poe task copies just the files named in `examples/benchmarks/files.json` into `.tmp/benchmark-work/`. Edit the originals in `examples/benchmarks/`. The task refreshes the working copies before each run. Its environments, executables, fixture data and results stay under `.tmp/`.  
If you downloaded the ZIP, unpack it into `.tmp/` in a matching checkout and replace `uv run poe bench-clients` below with `uv run python .tmp/miniproto-benchmarks/run.py`. That runs the downloaded sources in place and keeps their results in `.tmp/miniproto-benchmarks/`.

```sh
uv sync --group docs
uv run maturin develop --release --locked
uv run poe bench-clients setup --python-only
uv run poe bench-clients smoke --python-only
uv run poe bench-clients events
uv run poe bench-clients replay --python-only
```

The short stream has 4,300 messages and 16 history pages. The full stream lasts two minutes per client and handler. The Python event comparison takes about 16 minutes. Run a quiet machine on external power for repeatable results. The scripts use POSIX paths and uvloop. Use macOS or Linux, including WSL2 for Windows.  
The Python event run uses a local encrypted server. The four clients each start with 10,000 saved peers on one connection. Each reads 50 messages four times per second while 89,000 messages arrive in batches of ten. A fast handler checks the ID, peer and text. A second run adds a 2 ms sleep every tenth message. Timer resolution and queuing can stretch that sleep. In-memory sessions differ across libraries, as do event parsing, state writes and acknowledgement policies.  
The PyroBlack row uses a private setting, `client.storage.CACHE_WRITE_BATCH_INTERVAL = 0`. This lets the writer process repeated peer updates immediately. To reproduce the unmodified case separately after setup, use the following command. An incomplete stream fails validation and creates a .failed record instead of a score.

```sh
uv run poe bench-clients events --stock-pyroblack
```

## Run the complete matrix

Install Node.js with npm, Go, the .NET SDK and the platform build tools required by Cargo. The published runs used Node 26, Go 1.27.5, .NET 11 and Rust 1.101.0. Versions and dependency locks are included. Run setup with network access. The benchmarks below use local fixtures.

```sh
uv run poe bench-clients setup
uv run poe bench-clients smoke
uv run poe bench-clients offline
```

You can run these tasks individually in place of `offline`.

| Task      | Measurement                                                                                                                                                                                                                                                                                                                                                   |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `replay`  | All eleven readers receive the same boxed updates and history pages over pipes. Each child checks the contents and reports completion. Timing includes parsing, serial checks and the return signal. The observer records CPU and resident memory every 250 ms. Telegram networking, encryption and each client's own dispatcher are outside this experiment. |
| `events`  | Four Python clients receive encrypted pushes and issue actual history requests against the same local server.                                                                                                                                                                                                                                                 |
| `network` | Six encrypted senders handle state calls and upload and download parts over loopback. The server verifies request bytes.                                                                                                                                                                                                                                      |
| `latency` | The same senders use a relay that adds 25 ms in each direction. The concurrent cases exclude the single-caller grammers adapter.                                                                                                                                                                                                                              |
| `codecs`  | Compare complete serialized output first, then time eleven rotating rounds of four operations. Four Python workers also record the cost of the first call and peak RSS.                                                                                                                                                                                       |
| `storage` | Eleven measurements on in-memory and encrypted SQLite sessions with 100 and 10,000 saved peers.                                                                                                                                                                                                                                                               |
| `report`  | Recompute the page data from the complete local result set. A partial set cannot produce all charts.                                                                                                                                                                                                                                                          |

The default is one client at a time. `replay --jobs 3` overlaps three readers with staggered starts. Overlapping readers compete for resources. The published replay uses staggered starts 670 ms apart in groups of up to four readers. The higher-level Python measurements on the page ran one at a time.  
The replay runner checks every returned ID, the frame count and timing drift. A host that falls too far behind the send schedule will fail those checks. Inspect a failed client before drawing conclusions. A raw replay and a Python event run have different end points. Compare rows within a chart.  
The kit prints commands as it runs. The `results/` directory holds raw samples. The `charts/` directory holds the summaries. The full offline suite takes over an hour with sequential defaults. The script never updates the checkout's published measurements.

## Change a client version

Choose an exact release in the source kit. Use the same release across adapters for a client and refresh the corresponding lockfiles.

| Client | Where to set the version |
| --- | --- |
| miniproto | Use the checkout for the release you want to measure and rebuild its Rust extension. |
| Telethon, PyroBlack, Kurigram | Edit the client entry in `versions.json`. Setup installs that pin in each relevant Python environment. |
| Auragram | Update `auragram/Cargo.toml` and `loop/Cargo.toml` and refresh both Cargo locks. |
| grammers | Update the grammers crates in `grammers/Cargo.toml` and `netgram/Cargo.toml` and refresh both Cargo locks. |
| mtcute, MTKruto, Teleproto | Update `js/package.json` and `js/package-lock.json`. Keep the three mtcute packages together. |
| gotd | Update `github.com/gotd/td` in `gotd/go.mod` and refresh `go.sum`. |
| WTelegramClient | Update the package reference in `dotnet/dotnet.csproj`. |

Run `uv run poe bench-clients versions` to sync the checkout and package versions into `versions.json`. Then run `setup` and `smoke` before measuring. If a release changes an API or wire format, adapt the client and verify that it still performs the same work.  
Run `offline` for the whole matrix, or rerun the affected tasks and then `report`. Every client participates in `replay` and `codecs`. The Python clients also run `events`. miniproto, PyroBlack, Telethon, Auragram, grammers and mtcute run `network` and `latency`. Only miniproto runs `storage` and the optional `live` task. The report checks the versions recorded with each workload. For older results without version metadata, verify the original pins before reuse.  
Publish the measured versions and charts together. Keep the benchmark page focused on the current comparison. Blog posts preserve the measurements and versions from their publication date.

## Where the measurements come from

- `run.py` prepares separate environments and starts the requested task. `versions.json` lists the published software versions.
- `replay.py` builds the shared schedule and checks every reply. `read.py`, `js/read.mjs`, `gotd/cmd/replay/`, `dotnet/Replay.cs` and the Rust binaries under `grammers/` and `auragram/` implement the readers.
- `events_run.py` sends encrypted updates to the Python clients in `events.py`. The clients use their normal event handlers and public history calls with a synthetic login.
- `compare.py` checks identical bytes before rotating through the codec adapters. `loop/benchmark.py` controls the socket and delayed network trials, with `loop/delay.py` providing the relay.
- `report.py` reduces validated runs to chart data. The four CPU samples per second come from the client process. The live task in `live.py` is separate.

## Optional live measurement

Only this explicit command contacts Telegram. Set `MINIPROTO_API_ID` and `MINIPROTO_API_HASH` in your environment using your own application credentials. Keep them out of source control. No phone number, bot token or saved login is needed.

```sh
uv run poe bench-clients live --live
```

The runner creates a temporary transport key in memory. It requests the configuration once, then alternates eleven calls each to `help.getNearestDc()` and `help.getConfig()`, with 1.5 seconds between requests. It saves only the timing values, UTC date and requested data center in `results/live.json`. It stops on error. Respect any flood wait. Your network path will affect the result.  
Read the protocol guides and the published charts at https://miniproto.edm115.dev/benchmarks/. This source kit follows the MIT license of the miniproto checkout. Third-party clients retain their own licenses.

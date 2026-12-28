# Performance and benchmark interpretation

Source: https://edm115.github.io/miniproto/guides/performance-and-benchmarks/

[Explore the benchmark charts](https://edm115.github.io/miniproto/benchmarks.md) to compare clients, inspect a two-minute update stream and see how a 50 ms round trip changes a file transfer.  
Start with the operation you want to improve. A faster parser may make little difference to a transfer waiting for its network slot. A slow login read can dominate a tiny update if it expands a large session.

## Choose an experiment

| Question                                       | Command                                                                                                      | Included in the result                                                                                                                  |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------- |
| How long until my handler runs?                | `uv run poe bench-delivery --mode full`                                                                      | Encrypted loopback to a public callback, plus separate public history calls, with 1 or 10,000 saved peers                               |
| What does writing a cursor cost?               | `uv run poe bench-session-storage --backend both --peers 10000`                                              | In-memory and encrypted SQLite reads and awaited writes, with separate tracing                                                          |
| Should I offload media encryption?             | `uv run poe bench-media-envelopes --memory --responsiveness`                                                 | Independent local server processes, verified typed file RPCs, client CPU and separate memory and p99 latency passes                     |
| How large is a shared byte budget in practice? | `uv run poe bench-media-scheduler --clients 4 --shared-max-bytes 8388608 --wire-slots 8 --hold-ms 5`         | Simulated admission, charges and waiting with eight service slots                                                                       |
| Can a ready lane avoid setup delays?           | `uv run poe bench-media-scheduler --lanes 2 --transfers 2 --parts-per-transfer 2 --setup-ms 125 --hold-ms 8` | Eight 4 KiB probes while a second synthetic sender opens. The real scheduler and sender selection run without actual sockets or crypto. |
| Is the native parser helping?                  | `uv run poe bench-tl-fast-paths --mode full --breakdown`                                                     | Matched generated codecs, per-operation timings and a separate primitive/backend breakdown                                              |
| Does framing help on an actual socket?         | `uv run poe bench-transport-framing --loopback`                                                              | Python and Rust frame codecs on TCP loopback. Omitting `--loopback` compares a pre-fed pump with a legacy reader.                       |
| Did a change break a runtime invariant?        | `uv run poe bench-acceptance --mode full`                                                                    | Bounded scheduling, cancellation, reconnects, progress and resource checks                                                              |

## Reproduce the client comparison

The [source and lockfiles](https://github.com/EDM115/miniproto/tree/master/examples/benchmarks) are in `examples/benchmarks/`. The [benchmark page](https://edm115.github.io/miniproto/benchmarks.md#setup) also offers a ZIP of those files. In a checkout with uv, CPython 3.14 and Rust, start with the local Python comparison.

```sh
uv sync --group docs
uv run maturin develop --release --locked
uv run poe bench-clients setup --python-only
uv run poe bench-clients smoke --python-only
uv run poe bench-clients events
```

The setup command installs the other clients in their own environments. The smoke run checks the fixtures and delivery order with 4,300 messages. The event run uses 89,000 messages per client and handler. The full eight-run sequence takes about 16 minutes. Results go to `.tmp/benchmark-work/results/`. The kit README explains how to add the other runtimes and regenerate the chart data. Only `uv run poe bench-clients live --live` in this kit contacts Telegram.

## Capture a comparable run

Record the command, Python version, platform, native capabilities, event-loop backend, input size, warmup policy and whether the experiment uses a local or live path. Use the same release profile on both sides. A debug extension can dominate a benchmark.

The following focused commands complement those experiments.

```pwsh
uv run poe bench-runtime-paths
uv run poe bench-imports
uv run poe bench-acceptance
uv run poe bench-session-crypto
uv run poe bench-native-fallback-crypto
uv run poe bench-transport-framing
uv run poe bench-tl-fast-paths
uv run poe bench-media-scheduler
```

`uv run poe bench-imports` starts a fresh interpreter for each import or access case. Its reported seconds time only the child statement; process startup, optional `tracemalloc` setup and JSON output are excluded. The report also includes a traced `import miniproto` case with retained and peak allocation bytes.

`uv run poe bench-runtime-paths` checks correctness and heap behavior by default. Add `--check` for its host-relative timing thresholds. The scheduler report measures grants per second and requested bytes per permit. To measure transferred bytes per second, use a media transfer workload. The generic TL benchmark exercises a request with several fields and optional flags.  
The `request_gzip_*` rows start from serialized queries. They report the original and selected boxed TL sizes plus time spent deciding and compressing. A 1,560-byte repeated-text example selected 276 bytes, while a 16 KiB incompressible control remained 16 KiB. These numbers exclude envelope encryption and network latency.  
The `rpc_prepared_*` rows time 1,000 calls to `Client.invoke()` after an excluded warmup. The sender returns a prebuilt wire reply as a memory view, and each call checks the decoded state or Boolean acknowledgement. This isolates invocation, decoding and local observation. It excludes request serialization, encryption, server work and network time. To measure those costs together, use `bench-delivery` or `bench-media-envelopes`.

Match the command to the component under investigation. A native-versus-fallback crypto run measures that operation at its recorded input sizes. It says nothing about scheduler, update-handler or whole-client throughput. A runtime-path benchmark includes Python/C/Rust call-boundary costs that a microbenchmark may omit.

## Interpret the numbers

1. Use the same interpreter and installed package set. The package requires Python 3.13 or newer.
2. Record `native_available()` and the selected event-loop backend. A loaded Rust extension does not force every public operation onto Rust and debug loop mode can intentionally fall back to stdlib asyncio for known backend/debug incompatibilities.
3. Follow each benchmark's warm-up policy. The import benchmark intentionally measures first imports in fresh interpreters; runtime benchmarks may warm imports, caches or connection setup. Keep those first-run and warmed samples separate unless startup is the metric.
4. Keep the data shape, payload size, concurrency, queue policy and storage state the same. Changing one creates a different workload.
5. Report distributions and run-to-run variability where the benchmark emits them; a single fastest number is a poor regression signal.

`MemoryMonitor` snapshots can show RSS, traced Python allocations and object counts. An RSS reading can reflect a lifetime high-water mark. Tracing excludes most native allocation and changes execution time. Measure allocations separately from latency. The [observability guide](https://edm115.github.io/miniproto/guides/observability.md) explains the limits.

## Why the relative checks matter

The 72-byte pre-fed transport check requires a 2× improvement over the legacy reader. The TL check asks for 1.5× over **the same build's** generated fallback on the 64 or 256 KiB mix. In 0.3 development the frame check passed on macOS arm64. The TL mix reached 1.56× at 64 KiB and missed at 256 KiB with 1.19×. Both implementations improved in absolute terms. See [the timings and sampling method](https://edm115.github.io/miniproto/blog/codec.md).  
In six alternating pairs of the two-lane workload above, reusing a connected sender lowered the foreground p95 from 137.07 to 20.50 ms. With only eight probes this is the slowest probe. Total time stayed near 149 ms while peak charged bytes rose from 768 to 832 KiB. When establishing a connection is cheap and each socket has little available bandwidth, routing a burst to one socket can cost throughput.  
On synthetic clients with eight 5 ms service slots, a shared 8 MiB limit reduced peak charged bytes from 32 to 8 MiB and brought a foreground probe's 95th-percentile time to service from 85 to 11 ms. With no common bottleneck, the same smaller window cut aggregate simulated throughput by 69%. Both runs used 16 clients with four background transfers each. Charges are scheduled work. Measure your process separately.  
Read [the delivery investigation](https://edm115.github.io/miniproto/blog/peer-cache.md) and [the media worker experiment](https://edm115.github.io/miniproto/blog/parallel-media.md) for controls, hardware, sample counts and reproduction steps.

## Fake/local versus live boundaries

Use unit tests and fake/local benchmark paths for routine regression checks. Live Telegram integration and live media benchmarks require explicit gates and credentials. They can change account state and depend on datacenters, network policy, rate limits and external content, so local results do not reproduce those conditions.

The live media-limit benchmark uses Telegram sessions. Its known-size download concurrency defaults to 6; set `--download-concurrency` or `MINIPROTO_LIVE_BENCH_DOWNLOAD_CONCURRENCY` to change it. The report separates overall operation duration from byte-transfer duration; compare the same measure across runs. The multi-session download benchmark also uses live sessions and is opt-in. It requires `MINIPROTO_LIVE_BENCH=1`, `MINIPROTO_MULTI_SESSION_DOWNLOAD_BENCH=1` and the integration/production gates and credentials described in the [live benchmark setup](https://edm115.github.io/miniproto/project/development.md#live-media-limit-benchmark).

The documented live matrix uses an explicit opt-in and writes a chosen output directory:

```pwsh
$env:MINIPROTO_LIVE_BENCH = "1"
uv run poe bench-matrix --mode smoke --output .tmp/live-matrix
```

Do not run that command without authorized test credentials and an environment where its account-visible effects are acceptable. It is intentionally omitted from routine local validation. For the full credential variables, live-media variants and provisioning guidance, use [development notes](https://edm115.github.io/miniproto/project/development.md).

Media results also depend on transfer fairness, per-DC byte budgets, scheduling and network route. Read [the media guide](https://edm115.github.io/miniproto/guides/media.md) and [proxies and datacenters](https://edm115.github.io/miniproto/guides/proxies-and-datacenters.md) when those conditions change between samples.

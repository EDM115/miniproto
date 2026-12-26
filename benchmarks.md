# miniproto under load

Source: https://edm115.github.io/miniproto/benchmarks/

We timed a stream of 89,000 messages in four Python clients and replayed the same messages through eleven TL readers. The tests show CPU use, resident memory and time to clear a burst. [Browse the source](https://github.com/EDM115/miniproto/tree/master/examples/benchmarks) or [download the benchmark kit](https://edm115.github.io/miniproto/benchmarks/miniproto-benchmarks.zip) to run the experiments on your hardware.  
In the file test, miniproto downloaded 512 KiB parts at 424.82 MiB/s on encrypted loopback. With a 50 ms round trip, one request at a time reached 9.18 MiB/s and four overlapping requests reached 36.26 MiB/s.

## How to read these measurements
These are local experiments on an Apple M5 Max running macOS 27.3. We used miniproto 0.3.0 with a release Rust extension, CPython 3.14.8 and uvloop 0.24.0. All workloads use synthetic data except for the explicitly labelled public Telegram calls. A real account adds routing, rate limits and the connection to your data center. See the [benchmark guide](https://edm115.github.io/miniproto/guides/performance-and-benchmarks.md) to choose a workload or [tglib-bench](https://github.com/rojvv/tglib-bench) for a separate experiment with live transfers.  
We measured the client process separately from the local server. CPU time counts work across the client's threads. One CPU second means one core busy for a second or the same amount of work split between cores. RSS counts memory the operating system keeps resident, including the runtime and shared pages. A higher RSS after traffic stops can reflect memory that an allocator keeps for reuse.  
For a deeper look, read [how a worker affects a small request during a download](https://edm115.github.io/miniproto/blog/parallel-media.md), [why a single update can touch 10,000 peers](https://edm115.github.io/miniproto/blog/peer-cache.md) and [what happens when the update queue fills](https://edm115.github.io/miniproto/blog/update-gaps.md).

## Traffic

Each client checked 89,000 messages in order and processed 480 history pages of 50 messages. The second profile slept for 2 ms after each tenth message. The two-minute schedule starts with 10 quiet seconds, then 30 seconds at 300 messages/s, 30 seconds at 2,000/s, 30 seconds of bursts and 20 quiet seconds.

## Bursts

Each row summarizes one run, including ten bursts of 2,000 messages. CPU is the mean during 30 seconds at 2,000 messages per second. Peak memory is the largest of 481 resident memory readings.

### Encrypted Python clients

Measured from encrypted server writes to the application handler. PyroBlack 3.1.0 uses a zero cache-write delay. With the default 100 ms delay the test saw only 5,390 callbacks and rejected the run.

| Client | Profile | Median burst (ms) | Worst burst (ms) | CPU (%) | RSS start (MiB) | Peak (MiB) | End (MiB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| miniproto | Fast | 282.027 | 433.774 | 39.38 | 61.03 | 80.41 | 80.41 |
| miniproto | Pause | 738.696 | 795.992 | 36.49 | 61.19 | 79.27 | 78.72 |
| Telethon | Fast | 51.044 | 70.197 | 10.19 | 87.52 | 88.33 | 85.67 |
| Telethon | Pause | 481.757 | 492.578 | 8.87 | 87.5 | 88.23 | 85.02 |
| Kurigram | Fast | 342.747 | 352.619 | 41.86 | 95.02 | 114.95 | 114.95 |
| Kurigram | Pause | 829.833 | 871.449 | 41.57 | 95.16 | 115.47 | 115.47 |
| PyroBlack (tuned) | Fast | 177.218 | 205.003 | 22.4 | 103.25 | 204.14 | 204.14 |
| PyroBlack (tuned) | Pause | 563.913 | 602.447 | 28.14 | 103.19 | 204.72 | 204.72 |

### Raw replay

Measured from sending the boxed TL bytes over a pipe to confirming each batch. This excludes encryption, session storage and the library’s own event handler. Replay runs used staggered, overlapping processes. Encrypted clients ran one at a time.

| Client | Profile | Median burst (ms) | Worst burst (ms) | CPU (%) | RSS start (MiB) | Peak (MiB) | End (MiB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| miniproto | Fast | 12.603 | 13.046 | 2.54 | 25.83 | 30.58 | 30.58 |
| miniproto | Pause | 515.885 | 526.01 | 4.16 | 25.83 | 30.05 | 30.05 |
| Telethon | Fast | 15.789 | 19.346 | 2.93 | 64.19 | 64.56 | 64.56 |
| Telethon | Pause | 523.672 | 531.481 | 4.72 | 64.17 | 64.56 | 64.56 |
| PyroBlack | Fast | 13.92 | 18.234 | 2.58 | 93.53 | 93.7 | 93.7 |
| PyroBlack | Pause | 513.776 | 528.246 | 4.26 | 93.61 | 93.78 | 93.78 |
| Kurigram | Fast | 13.966 | 16.914 | 2.54 | 87.44 | 87.62 | 87.62 |
| Kurigram | Pause | 514.304 | 527.416 | 4.07 | 87.42 | 87.61 | 87.61 |
| grammers | Fast | 4.787 | 4.89 | 0.73 | 2.11 | 3.2 | 3.2 |
| grammers | Pause | 494.123 | 496.471 | 0.77 | 2.11 | 3.17 | 3.17 |
| Auragram | Fast | 1.083 | 1.143 | 0.34 | 2.11 | 2.62 | 2.62 |
| Auragram | Pause | 491.978 | 495.892 | 0.44 | 2.11 | 2.62 | 2.62 |
| gotd | Fast | 1.295 | 1.556 | 1.4 | 6.19 | 13.86 | 13.86 |
| gotd | Pause | 454.749 | 456.939 | 2.91 | 6.34 | 14.05 | 14.05 |
| WTelegramClient | Fast | 1.419 | 1.883 | 0.53 | 44.2 | 84.16 | 84.12 |
| WTelegramClient | Pause | 498.004 | 501.525 | 0.79 | 44.08 | 84.02 | 83.98 |
| mtcute | Fast | 1.911 | 4.19 | 1.5 | 62.3 | 80.64 | 74.64 |
| mtcute | Pause | 459.791 | 463.391 | 2.11 | 62.38 | 79.05 | 73.8 |
| MTKruto | Fast | 13.555 | 15.779 | 2.85 | 101.05 | 127.95 | 127.95 |
| MTKruto | Pause | 477.722 | 486.781 | 4.12 | 101.38 | 123.66 | 123.66 |
| Teleproto | Fast | 4.117 | 4.926 | 1.76 | 83.86 | 89.27 | 81.92 |
| Teleproto | Pause | 460.076 | 465.7 | 2.4 | 83.92 | 92.69 | 83.81 |

## History

Milliseconds to receive a 50-message page, p95 per phase of the encrypted comparison.

| Client | Profile | Before | 300/s | 2,000/s | Bursts | After |
| --- | --- | --- | --- | --- | --- | --- |
| miniproto | Fast | 2.324 | 64.799 | 71.173 | 141.205 | 3.872 |
| miniproto | Pause | 1.193 | 64.568 | 62.989 | 72.075 | 3.033 |
| Telethon | Fast | 3.502 | 1.889 | 2.323 | 32.8 | 2.448 |
| Telethon | Pause | 3.065 | 2.414 | 2.065 | 16.246 | 2.495 |
| Kurigram | Fast | 17.425 | 14.7 | 11.488 | 321.662 | 13.549 |
| Kurigram | Pause | 13.28 | 13.026 | 9.421 | 53.487 | 13.352 |
| PyroBlack (tuned) | Fast | 7.6 | 9.408 | 6.143 | 12.116 | 4.125 |
| PyroBlack (tuned) | Pause | 7.05 | 9.333 | 8.264 | 14.078 | 6.828 |

## Sessions

Median of eleven operations in microseconds on 100 or 10,000 saved peers. Cold SQLite includes key derivation.

| Operation | Memory · 100 | Memory · 10,000 | SQLite · 100 | SQLite · 10,000 |
| --- | --- | --- | --- | --- |
| Login · warm session | 6.375 | 6.375 | 6.5 | 6.416 |
| Cursor · warm session | 94.167 | 100.584 | 595.792 | 1242.083 |
| One peer · warm session | 11.125 | 11.958 | 11 | 11.125 |
| Save peer · warm session | 138.541 | 159.292 | 619.208 | 5587.709 |
| All peers · warm session | 59.917 | 6969.458 | 60.75 | 7443.75 |
| Login · cold session | 78.542 | 147.334 | 14546.709 | 16386.959 |
| Cursor · cold session | 110.375 | 189.125 | 15278.958 | 16977.375 |
| One peer · cold session | 465.916 | 36918.875 | 14923.417 | 53920.042 |
| Save peer · cold session | 513.041 | 38758.125 | 15333.083 | 59575 |
| All peers · cold session | 274.667 | 24464.792 | 14680.083 | 40436.209 |

## Live

On 2026-12-26 UTC the first configuration request to DC 2 took 1164.31 ms including transport key setup. Subsequent requests shared the connection and waited 1.5 seconds between calls. No account signed in.

| Pair | help.getNearestDc() (ms) | help.getConfig() (ms) |
| --- | --- | --- |
| 1 | 32.427 | 21.858 |
| 2 | 23.897 | 20.514 |
| 3 | 20.571 | 26.985 |
| 4 | 19.801 | 22.376 |
| 5 | 30.091 | 75.447 |
| 6 | 72.099 | 80.397 |
| 7 | 60.362 | 73.758 |
| 8 | 71.581 | 72.001 |
| 9 | 80.546 | 65.434 |
| 10 | 68.741 | 71.871 |
| 11 | 71.591 | 73.647 |

## Requests

Each client called updates.getState() and checked the response over a warm connection. Times are medians of six run averages. The last two columns use sixteen callers on one socket. A dash means the grammers sender could only run one caller.

### Local

| Client | Calls/s | Time (ms) | CPU (µs/call) | Calls/s (16 callers) | CPU (µs/call, 16 callers) |
| --- | --- | --- | --- | --- | --- |
| miniproto 0.3.0 | 11304 | 0.088 | 50.7 | 51801 | 19.1 |
| PyroBlack 3.1.0 | 3314 | 0.302 | 237.3 | 4860 | 205.1 |
| Telethon 1.46.0 | 7755 | 0.129 | 63.7 | 20317 | 37.5 |
| Auragram 1.0.1 | 19175 | 0.052 | 19 | 108980 | 8.4 |
| mtcute 0.32.9 | 16007 | 0.062 | 50 | 49103 | 29.6 |
| grammers 0.12.0 | 26192 | 0.038 | 12.3 | — | — |

### 50 ms round trip

| Client | Calls/s | Time (ms) | CPU (µs/call) | Calls/s (16 callers) | CPU (µs/call, 16 callers) |
| --- | --- | --- | --- | --- | --- |
| miniproto 0.3.0 | 19 | 52.448 | 276.7 | 306 | 69.6 |
| PyroBlack 3.1.0 | 19 | 52.718 | 702.6 | 301 | 402.1 |
| Telethon 1.46.0 | 19 | 52.352 | 329.2 | 303 | 96 |
| Auragram 1.0.1 | 19 | 52.26 | 71.5 | 306 | 21.6 |
| mtcute 0.32.9 | 19 | 52.617 | 705.2 | 303 | 166.1 |
| grammers 0.12.0 | 19 | 52.198 | 62.7 | — | — |

## Transfers

We checked 512 KiB parts over one warm connection. The relay added 25 ms in each direction without a bandwidth limit. Each cell represents the median of six runs. CPU cost counts only the client. The timer excludes disk writes and login.

### Local

| Client | Download (MiB/s) | CPU (s/GiB down) | Upload (MiB/s) | CPU (s/GiB up) |
| --- | --- | --- | --- | --- |
| miniproto 0.3.0 | 424.82 | 1.31 | 427.8 | 1.19 |
| PyroBlack 3.1.0 | 90.14 | 10.19 | 90.78 | 10.02 |
| Telethon 1.46.0 | 52.84 | 18.11 | 32.1 | 30.51 |
| Auragram 1.0.1 | 270.11 | 2.7 | 268.63 | 2.65 |
| mtcute 0.32.9 | 165.04 | 6.42 | 157.89 | 7.14 |
| grammers 0.12.0 | 377.42 | 1.64 | 64.91 | 14.5 |

### 50 ms round trip

| Client | Download (MiB/s) | CPU (s/GiB down) | Upload (MiB/s) | CPU (s/GiB up) |
| --- | --- | --- | --- | --- |
| miniproto 0.3.0 | 9.18 | 2.8 | 9.18 | 2.6 |
| PyroBlack 3.1.0 | 8.19 | 16.43 | 8.36 | 13.8 |
| Telethon 1.46.0 | 7.65 | 24.99 | 7.35 | 31.26 |
| Auragram 1.0.1 | 8.97 | 5.2 | 8.91 | 5.92 |
| mtcute 0.32.9 | 8.57 | 12.61 | 8.54 | 14.96 |
| grammers 0.12.0 | 9.14 | 2.87 | 7.98 | 19.56 |

### 50 ms round trip with four requests in flight

| Client | Download (MiB/s) | CPU (s/GiB down) | Upload (MiB/s) | CPU (s/GiB up) |
| --- | --- | --- | --- | --- |
| miniproto 0.3.0 | 36.26 | 2.18 | 36.52 | 2.16 |
| PyroBlack 3.1.0 | 32.83 | 13.47 | 33.25 | 13.17 |
| Telethon 1.46.0 | 30.79 | 18.08 | 28.21 | 30.39 |
| Auragram 1.0.1 | 31.73 | 4.27 | 36.13 | 3.9 |
| mtcute 0.32.9 | 35.59 | 8.45 | 35.47 | 8.57 |

## Startup

Each run imported the library and serialized help.getConfig() in a fresh interpreter. Peak memory includes Python. The timer excludes interpreter startup. Both columns show the median of eleven runs.

| Client | Time (ms) | Peak RSS (MiB) |
| --- | --- | --- |
| miniproto 0.3.0 | 3.216 | 26.906 |
| Telethon 1.46.0 | 55.221 | 66.234 |
| PyroBlack 3.1.0 | 331.698 | 94.203 |
| Kurigram 2.2.28 | 314.206 | 88.375 |

## Codecs

All eleven clients produced the same bytes. Each figure is the median of eleven process averages. Timings exclude transport and encryption. File payloads are 512 KiB each.

| Client | Encode a history request (ns) | Read a file hash (ns) | Encode a 512 KiB upload part (µs) | Read a 512 KiB CDN reply (µs) |
| --- | --- | --- | --- | --- |
| miniproto 0.3.0 | 285.195 | 193.586 | 6.263 | 6.211 |
| Telethon 1.46.0 | 404.919 | 622.1 | 14.314 | 6.665 |
| PyroBlack 3.1.0 | 924.54 | 531.755 | 14.512 | 6.908 |
| Kurigram 2.2.28 | 924.021 | 525.91 | 14.374 | 6.524 |
| grammers 0.12.0 | 78.837 | 18.717 | 6.138 | 8.641 |
| Auragram 1.0.1 | 16.295 | 17.781 | 6.291 | 6.136 |
| gotd 0.180.0 | 58.56 | 26.72 | 21.426 | 23.175 |
| WTelegramClient 4.4.14 | 109.595 | 158.168 | 68.041 | 42.346 |
| mtcute 0.32.9 | 278.848 | 144.77 | 15.037 | 8.754 |
| MTKruto 0.224.1 | 846.788 | 306.508 | 21.276 | 11.459 |
| Teleproto 1.237.1 | 409.275 | 151.255 | 16.274 | 10.524 |

## Setup

In a miniproto 0.3.0 checkout, run `uv run poe bench-clients setup --python-only`, then `uv run poe bench-clients smoke --python-only` and `uv run poe bench-clients events`. The ZIP includes standalone instructions. Client packages stay in isolated environments. Only the opt-in live task calls Telegram.

---
title: "Why four bytes used to load 2,303 classes"
description: "Decode InputPeerSelf in a fresh Python process and follow the changes that cut the cost of importing Telegram's raw API."
slug: /blog/raw-shards/
generated: false
template: splash
prev: false
next: false
order: 1
date: "2026-12-26"
tags: ["Performance", "Schema"]
---

You can fit a reference to your own Telegram account in four bytes. [`InputPeerSelf`](../reference/telegram/types/base/input-peer-self.md) has no fields. Write its constructor ID in little-endian order and you're done.  
In July 2026, if you wanted to decode those four bytes with miniproto, Python would build 2,303 classes before you got to call `decode_object()`. You could leave out the call and pay the same price.

## What came with the import

We wanted to give you access to Telegram methods that lacked a high-level helper. The [first project plan](https://github.com/EDM115/miniproto/blob/9ac256b5ab50ba3106adf918c50b563c4b0c04cd/PLAN.md?plain=1#L13-L18) called for typed Python classes with their own serializers. By shipping them with the package, we let you build a request without downloading a schema at startup.  
At [layer 223](https://github.com/EDM115/miniproto/blob/664a56c889b80c30b80557d461c648abc514511a/docs/raw-api.md?plain=1#L3-L15), we put 1,546 constructors in `types.py` and 757 requests in `functions.py`. Python runs a package's initializer before importing a submodule. Even `from miniproto.tl import decode_object` went through the [top-level import of `Client`](https://github.com/EDM115/miniproto/blob/664a56c889b80c30b80557d461c648abc514511a/src/miniproto/__init__.py#L3-L6). The [client imported both files](https://github.com/EDM115/miniproto/blob/664a56c889b80c30b80557d461c648abc514511a/src/miniproto/client.py#L85). Python ran each class definition and its `@dataclass` decorator, then kept the classes in memory.  
We'd just [cached the constructor lookup](https://github.com/EDM115/miniproto/blob/3532ce3b933aff406574e8efc1806611d3309a93/src/miniproto/tl/codec.py#L331-L338) to avoid merging two dictionaries on each decode. That left a catch for anyone trying to defer imports. The first call still needed both dictionaries, with a Python class for each ID. We'd have moved the wait to the first message.

## Picking a file from four bytes

In [the July proposal](https://github.com/EDM115/miniproto/blob/e6e4238a692cbdd67168bc8b00e7ca212aed595b/plans/010-lazy-load-generated-raw-api.md?plain=1#L93-L108) we ruled out a separate Python module per class. You'd have to install thousands of files and Python would have to find and open one for each new type. We [settled on 64 modules for types and 32 for requests](https://github.com/EDM115/miniproto/blob/e6e4238a692cbdd67168bc8b00e7ca212aed595b/plans/010-lazy-load-generated-raw-api.md?plain=1#L63-L66). We call each of these private modules a shard.  
We wanted to keep updates to the generated code easy to review. Divide an alphabetical list into fixed-size groups and a new name near the start can push a class across each subsequent boundary. [Our generator](https://github.com/EDM115/miniproto/blob/e6e4238a692cbdd67168bc8b00e7ca212aed595b/tools/schema/generate.py#L144-L158) takes the low six bits of a type ID or the low five of a request ID. As long as Telegram keeps the ID, the class stays put.  
Take `c9 7e a0 7d`. Read it as an unsigned little-endian integer and you get `0x7da07ec9`. The calculation `0x7da07ec9 & 63` gives 9. In July we recorded the full module path alongside the name `InputPeerSelf` in a generated registry. Today we store just the bucket number.  
You can start with the name in Python or [look it up by ID](https://github.com/EDM115/miniproto/blob/e6e4238a692cbdd67168bc8b00e7ca212aed595b/src/miniproto/raw/_registry.py#L8644-L8651) while decoding a message. Both routes lead to `bucket_09.py`. We cache the class on `miniproto.raw.types`, so `type(peer) is types.InputPeerSelf` works whichever route you took first. We keep the public module name for pickle and ship the signatures in `.pyi` files for your editor.

## How much work moved to first use?

An [early sample](https://github.com/EDM115/miniproto/blob/e6e4238a692cbdd67168bc8b00e7ca212aed595b/plans/010-lazy-load-generated-raw-api.md?plain=1#L40) put `import miniproto` at 2.17 seconds. We measured again before changing the generator and got 4.09 seconds. For the [July comparison](https://github.com/EDM115/miniproto/blob/e6e4238a692cbdd67168bc8b00e7ca212aed595b/plans/010-lazy-load-generated-raw-api.md?plain=1#L229-L231) we used the second baseline so both sides came from the same machine.

| Cost of importing miniproto       | Two files | With shards |
| --------------------------------- | --------: | ----------: |
| Elapsed time                      |    4.09 s |     0.552 s |
| Traced Python memory still in use |  65.6 MiB |    15.7 MiB |

The [benchmark](https://github.com/EDM115/miniproto/blob/e6e4238a692cbdd67168bc8b00e7ca212aed595b/tools/bench/benchmark_imports.py#L30-L62) started the clock inside a fresh interpreter. We took the median of five runs after the change and measured allocations in a separate pass with `tracemalloc`. The memory row excludes native allocations. We also alternated warmed decodes in one process. Decode time increased by about 0.7%, within the 5% limit we'd set.  
The first decode loaded one shard. In that July build it contained [28 classes](https://github.com/EDM115/miniproto/blob/e6e4238a692cbdd67168bc8b00e7ca212aed595b/src/miniproto/raw/_types_shards/bucket_09.py#L2066-L2095). Python still had to create all 28.

## Leave the other classes for later

In November we [traced more startup work](https://github.com/EDM115/miniproto/blob/a1c5bc58128e2affe582be1b1c3e537d310cb7c5/plans/audit-2026-11-30/02-performance.md?plain=1#L68-L78) to the raw package initializer and hundreds of generated RPC exceptions. In 0.2 we began loading [raw namespaces](https://github.com/EDM115/miniproto/blob/91a50425f04f6b29d2c739247cd2f3ae8618d4fc/src/miniproto/raw/__init__.py#L15-L23) and [exception classes](https://github.com/EDM115/miniproto/blob/91a50425f04f6b29d2c739247cd2f3ae8618d4fc/src/miniproto/errors.py#L684-L697) on demand. Inside [bucket 09](https://github.com/EDM115/miniproto/blob/91a50425f04f6b29d2c739247cd2f3ae8618d4fc/src/miniproto/raw/_types_shards/bucket_09.py#L2163-L2193), the class count had grown to 29. The very next definition after `InputPeerSelf` was `InputMediaWebPage`.  
In 0.3 we moved the class definitions inside a function in each shard. Python can now import the module and run just the branch for the name you requested. Try this in a fresh interpreter with miniproto 0.3. The last three lines inspect a private module so you can see which classes exist inside it.

```python
import sys

from miniproto.raw import types
from miniproto.tl import decode_object

print("InputPeerSelf" in dir(types), "InputPeerSelf" in vars(types))
wire = bytes.fromhex("c9 7e a0 7d")
peer, end = decode_object(wire)
assert end == len(wire)
assert type(peer) is types.InputPeerSelf
print(peer, peer.serialize().hex())

shard = sys.modules["miniproto.raw._types_shards.bucket_09"]
print("InputPeerSelf" in vars(shard), "InputMediaWebPage" in vars(shard))
assert types.InputMediaWebPage is shard.InputMediaWebPage
```

The first `print` gives you `True False`. You can discover the name with `dir` before Python has built the class. After `InputPeerSelf() c97ea07d` you'll see `True False` again. Even inside the shard, the web page class won't exist until the last line asks for it.  
Across eleven fresh processes per build, [importing the types module and resolving this one class](./codec.md#dont-forget-first-use) fell from 28.43 to 8.99 ms. Asking for all 2,708 declarations at [layer 238](./layer-upgrade.md) took 648 and 600 ms. You can give up most of the benefit by walking `dir(types)` and calling `getattr` on each name.  
From a checkout, run `uv run poe bench-imports --runs 5` and compare the `raw_modules` lists. On this build `import miniproto` loads zero shards. Importing `Client` and `ClientConfig` loads six because the update manager names six types it handles while logged out. Look at `first_decode` and you'll find just bucket 09.

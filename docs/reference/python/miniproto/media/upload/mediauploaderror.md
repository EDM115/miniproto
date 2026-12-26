---
title: "miniproto.media.upload.MediaUploadError"
description: "Raised for invalid part counts, incomplete sources or spools, and exhausted save failures."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.media.upload.MediaUploadError"
source_path: "src/miniproto/media/upload.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/upload.py#L51"
aliases: ["miniproto.media.MediaUploadError"]
module: "miniproto.media.upload"
---

## `miniproto.media.upload.MediaUploadError`

Bases: <code>RuntimeError</code>

Raised for invalid part counts, incomplete sources or spools, and exhausted save failures.

Transport, RPC, cancellation and source exceptions propagate unchanged. This error marks a part cap that cannot fit 512 KiB parts, a source that ends before its measured length or returns more bytes than requested, an incomplete temporary write, or a save result other than `True` or `BoolTrue` after retries are exhausted.

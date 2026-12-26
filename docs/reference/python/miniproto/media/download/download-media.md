---
title: "miniproto.media.download.download_media"
description: "Resolve media and materialize it through :func:`download_file`."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.download.download_media"
source_path: "src/miniproto/media/download.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/download.py#L2013"
aliases: ["miniproto.media.download_media"]
module: "miniproto.media.download"
---

## `miniproto.media.download.download_media()`

```python
download_media(invoke: RawInvoker, media: object, destination: Destination = None, **kwargs: Any) -> MediaDownloadResult
```

Resolve media and materialize it through :func:`download_file`.

**Parameters:**

- **invoke** (<code>RawInvoker</code>) – Async raw-RPC invoker used for file requests.
- **media** (<code>object</code>) – A :class:`Media`, file ID, raw document, photo, message, story, web document or input file location. Protected sources support uncached in-memory playback only.
- **destination** (<code>[Destination](/reference/python/miniproto/media/download/destination/)</code>) – In-memory, path or binary-stream destination forwarded to :func:`download_file`.
- **kwargs** (<code>Any</code>) – Download options forwarded to :func:`download_file`, missing cache keys and total sizes are inferred when possible.

**Returns:**

- <code>[MediaDownloadResult](/reference/python/miniproto/media/download/mediadownloadresult/)</code> – The same result and destination-ownership semantics as :func:`download_file`.

**Raises:**

- <code>[MediaDownloadError](/reference/python/miniproto/media/download/mediadownloaderror/)</code> – The supplied media cannot produce a download location.
- <code>[MediaIntegrityError](/reference/python/miniproto/media/download/mediaintegrityerror/)</code> – Enabled plain-file verification fails.
- <code>[CdnIntegrityError](/reference/python/miniproto/media/cdn/cdnintegrityerror/)</code> – CDN hash coverage or digest verification fails.
- <code>CancelledError</code> – The transfer is cancelled, with the cleanup conditions described by :func:`download_file`.

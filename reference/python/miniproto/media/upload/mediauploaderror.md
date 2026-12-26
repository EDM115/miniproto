# miniproto.media.upload.MediaUploadError

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/mediauploaderror/

## `miniproto.media.upload.MediaUploadError`

Bases: <code>RuntimeError</code>

Raised for invalid part counts, incomplete sources or spools, and exhausted save failures.

Transport, RPC, cancellation and source exceptions propagate unchanged. This error marks a part cap that cannot fit 512 KiB parts, a source that ends before its measured length or returns more bytes than requested, an incomplete temporary write, or a save result other than `True` or `BoolTrue` after retries are exhausted.

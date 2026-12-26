# miniproto.file_id.DecodedFileId

Source: https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decodedfileid/

## `miniproto.file_id.DecodedFileId`

```python
DecodedFileId(kind: FileIdKind, id: int, access_hash: int, file_reference: bytes, dc_id: int | None = None, size: int | None = None, file_name: str | None = None, mime_type: str | None = None, thumb_size: str = '') -> None
```

Decoded local file-id fields used to recreate a media location or input media.

**Attributes:**

- **kind** (<code>FileIdKind</code>) – Encoded media kind, either `"document"` or `"photo"`.
- **id** (<code>int</code>) – Telegram document or photo ID.
- **access_hash** (<code>int</code>) – Telegram access hash required for reuse.
- **file_reference** (<code>bytes</code>) – Telegram file reference required for reuse.
- **dc_id** (<code>int | None</code>) – Optional data-center ID retained as metadata.
- **size** (<code>int | None</code>) – Optional known media size retained as metadata.
- **file_name** (<code>str | None</code>) – Optional document filename retained as metadata.
- **mime_type** (<code>str | None</code>) – Optional MIME type retained as metadata.
- **thumb_size** (<code>str</code>) – Input-location thumbnail size, defaulting to the empty size.

## Public members

- [`to_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decodedfileid/to-media.md) — Build a `Media` value retaining the encoded file location.
- [`to_input_media()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decodedfileid/to-input-media.md) — Build the matching Telegram input-media object.

"""Metadata shared by download locations and reusable file IDs."""

from miniproto.raw import types


def document_file_name(attributes: tuple[object, ...]) -> str | None:
    """Return the document's declared file name when present.

    Args:
        attributes: Telegram document attributes to search.
    """
    return next((item.file_name for item in attributes if isinstance(item, types.DocumentAttributeFilename)), None)


def largest_photo_size(sizes: tuple[object, ...]) -> tuple[int | None, str]:
    """Select the largest downloadable photo variant and its exact byte length.

    Args:
        sizes: Telegram photo-size variants, including progressive size steps.
    """
    largest = None
    selected = ""
    for item in sizes:
        # Cached, stripped and vector previews already contain their payload and have no remote range
        if not isinstance(item, types.PhotoSize | types.PhotoSizeProgressive) or not item.type:
            continue
        length = max(item.sizes, default=0) if isinstance(item, types.PhotoSizeProgressive) else item.size
        if length > 0 and (largest is None or length > largest):
            largest, selected = length, item.type
    return largest, selected

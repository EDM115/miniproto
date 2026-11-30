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
    fallback = ""
    for item in sizes:
        thumb = getattr(item, "type", None)
        if not isinstance(thumb, str):
            continue
        fallback = thumb
        length = (
            max(item.sizes, default=None)
            if isinstance(item, types.PhotoSizeProgressive)
            else getattr(item, "size", None)
        )
        if isinstance(length, int) and (largest is None or length > largest):
            largest, selected = length, thumb
    return (largest, selected) if largest is not None else (None, fallback)

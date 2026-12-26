"""Blocking media I/O with ownership preserved across task cancellation."""

import asyncio
from collections.abc import Callable
from contextlib import suppress
from contextvars import copy_context
from functools import partial
from typing import Any


async def run_io[T](
    operation: Callable[..., T],
    *args: Any,
    on_cancel: Callable[[T], object] | None = None,
    finish_on_cancel: bool = False,
    **kwargs: Any,
) -> T:
    """Join an active thread before cancellation unwinds its resources.

    Args:
        operation: Synchronous filesystem operation to perform outside the event loop.
        args: Positional arguments for the operation.
        on_cancel: Release a resource returned by an operation that completed during cancellation.
        finish_on_cancel: Deliver the result of an irreversible final commit even if cancellation arrives while it is running.
        kwargs: Named arguments for the operation.
    """
    loop = asyncio.get_running_loop()
    if kwargs:
        operation = partial(operation, **kwargs)
    task = loop.run_in_executor(None, copy_context().run, operation, *args)
    try:
        return await asyncio.shield(task)
    except asyncio.CancelledError:
        while not task.done():
            with suppress(asyncio.CancelledError):
                await asyncio.wait((task,))
        if finish_on_cancel:
            return task.result()
        if not task.cancelled() and task.exception() is None and on_cancel is not None:
            cleanup = loop.run_in_executor(None, copy_context().run, on_cancel, task.result())
            while not cleanup.done():
                with suppress(asyncio.CancelledError):
                    await asyncio.wait((cleanup,))
            if not cleanup.cancelled():
                cleanup.exception()
        raise

from collections.abc import Callable
from concurrent.futures import Future
import queue as stdlib_queue
import threading
from typing import TypeVar

T = TypeVar("T")


class ProcessingQueue:
    """A single global, strict-sequential Queue.

    Jobs run one at a time on one worker thread, in the order they were enqueued.
    """

    def __init__(self) -> None:
        self._jobs: stdlib_queue.Queue[tuple[Callable[[], object], Future]] = (
            stdlib_queue.Queue()
        )
        self._worker = threading.Thread(
            target=self._run_jobs,
            name="reelbot-queue",
            daemon=True,
        )
        self._worker.start()

    def submit(self, job: Callable[[], T]) -> Future[T]:
        """Enqueue a job and return a future for its result."""
        future: Future[T] = Future()
        self._jobs.put((job, future))
        return future

    def _run_jobs(self) -> None:
        while True:
            job, future = self._jobs.get()
            try:
                result = job()
            except BaseException as error:
                future.set_exception(error)
            else:
                future.set_result(result)

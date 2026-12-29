"""Ticket #10: global strict-sequential Queue."""

from threading import Event

import pytest

from reelbot.queue import ProcessingQueue


def test_processing_queue_runs_jobs_one_at_a_time_in_enqueue_order():
    processing_queue = ProcessingQueue()
    events = []
    first_started = Event()
    release_first = Event()

    def first_job():
        events.append("first-start")
        first_started.set()
        assert release_first.wait(timeout=5)
        events.append("first-end")
        return "first"

    def second_job():
        events.append("second-start")
        return "second"

    first = processing_queue.submit(first_job)
    assert first_started.wait(timeout=5)
    second = processing_queue.submit(second_job)
    assert events == ["first-start"]

    release_first.set()

    assert first.result(timeout=5) == "first"
    assert second.result(timeout=5) == "second"
    assert events == ["first-start", "first-end", "second-start"]


def test_processing_queue_propagates_failure_and_runs_later_jobs():
    processing_queue = ProcessingQueue()

    def failing_job():
        raise RuntimeError("boom")

    failed = processing_queue.submit(failing_job)
    succeeded = processing_queue.submit(lambda: "ok")

    with pytest.raises(RuntimeError, match="boom"):
        failed.result(timeout=5)
    assert succeeded.result(timeout=5) == "ok"

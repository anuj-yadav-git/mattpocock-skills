from reelbot.domain import (
    OutcomeStatus,
    RepositoryCloner,
    RepositoryLookup,
    RepositoryOutcome,
    Share,
)
from reelbot.download import download_repository
from reelbot.extract import extract_mentions
from reelbot.queue import ProcessingQueue
from reelbot.resolve import resolve_mention

_GLOBAL_QUEUE = ProcessingQueue()


def handle_share(
    share: Share,
    destination: str,
    lookup: RepositoryLookup,
    clone: RepositoryCloner,
    queue: ProcessingQueue | None = None,
) -> list[RepositoryOutcome]:
    """Resolve and download the repositories mentioned in a Share, one at a time.

    Shares are processed serially through the global strict-sequential Queue (or
    an injected queue for tests). Repositories within a Share are processed in
    order of first mention, each fully resolved and downloaded before the next
    starts.
    """
    processing_queue = _GLOBAL_QUEUE if queue is None else queue
    return processing_queue.submit(
        lambda: _handle_share_sequentially(share, destination, lookup, clone)
    ).result()


def _handle_share_sequentially(
    share: Share,
    destination: str,
    lookup: RepositoryLookup,
    clone: RepositoryCloner,
) -> list[RepositoryOutcome]:
    outcomes: list[RepositoryOutcome] = []
    for mention in extract_mentions(share):
        repository = resolve_mention(mention, lookup)
        if repository is None:
            outcomes.append(
                RepositoryOutcome(mention=mention, status=OutcomeStatus.UNRESOLVED)
            )
            continue
        status = download_repository(repository, destination, clone)
        outcomes.append(RepositoryOutcome(mention=mention, status=status))
    return outcomes

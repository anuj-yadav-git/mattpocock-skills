from reelbot.domain import (
    OutcomeStatus,
    RepositoryCloner,
    RepositoryLookup,
    RepositoryOutcome,
    Share,
)
from reelbot.download import download_repository
from reelbot.extract import extract_mentions
from reelbot.resolve import resolve_mention


def handle_share(
    share: Share,
    destination: str,
    lookup: RepositoryLookup,
    clone: RepositoryCloner,
) -> list[RepositoryOutcome]:
    """Resolve and download the repositories mentioned in a Share, one at a time.

    Repositories are processed in order of first mention, each fully resolved and
    downloaded before the next starts.
    """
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

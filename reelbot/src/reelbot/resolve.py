from reelbot.domain import RepositoryLookup


def resolve_mention(mention: str, lookup: RepositoryLookup) -> str | None:
    """Resolve a repository full name mention to a repository, or None if unresolvable."""
    if lookup.is_repository(mention):
        return mention
    return None

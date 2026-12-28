from reelbot.domain import RepoLookup


def resolve_mention(mention: str, repo_lookup: RepoLookup) -> str | None:
    """Resolve a repo full name mention to a GitHub repository, or None if unresolvable."""
    if repo_lookup.is_repo(mention):
        return mention
    return None

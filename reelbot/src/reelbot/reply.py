from reelbot.domain import RepositoryOutcome


def summary_reply(outcomes: list[RepositoryOutcome]) -> str:
    """Produce the DM reply summary from the repository outcomes."""
    return "\n".join(f"{outcome.mention}: {outcome.status}" for outcome in outcomes)

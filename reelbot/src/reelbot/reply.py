from reelbot.domain import RepoOutcome


def summary_reply(outcomes: list[RepoOutcome]) -> str:
    """Produce the DM reply summary from the repo outcomes."""
    lines = [f"{outcome.mention}: {outcome.status}" for outcome in outcomes]
    return "\n".join(lines)

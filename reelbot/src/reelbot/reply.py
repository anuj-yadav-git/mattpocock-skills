from reelbot.domain import ReplySender, RepositoryOutcome


def summary_reply(outcomes: list[RepositoryOutcome]) -> str:
    """Produce the DM reply summary from the repository outcomes."""
    return "\n".join(f"{outcome.mention}: {outcome.status}" for outcome in outcomes)


def send_summary_reply(outcomes: list[RepositoryOutcome], sender: ReplySender) -> None:
    """Send the formatted summary as one reply message via the sender."""
    sender.send(summary_reply(outcomes))

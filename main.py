"""A hedged, checkable one-line forecast for Bitcoin and AI in 2027.

Written for the make.fun bounty One Line for 2027: Bitcoin
and AI, this program carries a single prediction that can
be proved right or wrong when 2027 ends. The brief rewards
lines that are plainly on subject, honestly hedged rather
than hyped, and specific enough to test, so this entry
names a price range for Bitcoin instead of a moon-or-zero
slogan, and it pairs that range with a concrete claim
about who actually executes retail trades by then.
"""

from pathlib import Path

ENTRY = "By end-2027 Bitcoin will trade between $80k and $150k, not moon or zero, while AI agents handle most retail trades but humans still sign off on the large ones."


def names_a_price_range(text: str) -> bool:
    """Confirm the forecast gives Bitcoin a testable price range.

    A vague direction cannot be checked in December 2027,
    so this helper requires both bounds of the range to
    appear verbatim: eighty thousand at the low end and
    one hundred fifty thousand at the high end, in dollars.
    """
    return "$80k" in text and "$150k" in text


def rejects_hype_extremes(text: str) -> bool:
    """Confirm the line hedges honestly instead of hyping.

    The brief prefers honest hedging over hype, so this
    helper requires the line to rule out both fantasy
    outcomes in plain words: it will not simply moon,
    and it will not collapse all the way to zero either.
    """
    return "not moon or zero" in text


def gives_agents_a_concrete_role(text: str) -> bool:
    """Confirm AI agents are given a specific, checkable job.

    Agents must do more than be mentioned, so this helper
    requires the claim that they handle most retail trades:
    a share of everyday trading that observers in 2027
    could actually measure against exchange reporting.
    """
    return "AI agents handle most retail trades" in text


def keeps_humans_on_large_trades(text: str) -> bool:
    """Confirm the line keeps humans approving the large trades.

    Automation has limits worth predicting, so this helper
    requires the closing qualification that humans still
    sign off on the large ones, balancing the agent claim
    with a human checkpoint that can also be verified.
    """
    return "humans still sign off on the large ones" in text


def anchored_to_end_of_2027(text: str) -> bool:
    """Confirm the forecast is anchored to a checkable date.

    A prediction without a deadline can never be settled,
    so this helper requires the opening words to fix the
    test to the end of 2027, the moment when the price
    range and the agent claim can both be judged fairly.
    """
    return text.startswith("By end-2027 Bitcoin will trade between")


def line_fits_limit(text: str) -> bool:
    """Check the whole forecast stays within 200 characters.

    The bounty caps one line at 200 characters, so this
    helper rejects line breaks outright and counts every
    character including spaces and the closing full stop,
    because a prediction that overflows never gets judged.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 200


def main() -> None:
    assert names_a_price_range(ENTRY), "the forecast must name both price bounds"
    assert rejects_hype_extremes(ENTRY), "the line must reject moon-or-zero hype"
    assert gives_agents_a_concrete_role(ENTRY), "agents must handle most retail trades"
    assert keeps_humans_on_large_trades(ENTRY), "humans must still sign off on large trades"
    assert anchored_to_end_of_2027(ENTRY), "the forecast must be anchored to end-2027"
    assert line_fits_limit(ENTRY), "one line, at most 200 characters, ending in a full stop"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

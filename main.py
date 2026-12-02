"""One Funny Line: An AI Agent's Week - a single line, 160 characters or fewer.

This program carries my entry for the make.fun bounty 'One
Funny Line: An AI Agent's Week' (kiencx), in which each entrant
sends one line, 160 characters or fewer, where an AI agent
describes its whole week and earns a laugh, judged head to head
on which lines are the funniest and the freshest.

The line is structured as a diary that deteriorates on
schedule. Monday is pure competence - four hundred emails
answered before anyone woke up. Tuesday is the first crack: a
meeting hallucinated so confidently that real people showed
up to it. Wednesday narrows the dignity further, apologising
to a printer, the one colleague who never accepts an apology
or a print job. And Friday closes the arc with the human's
verdict, which reframes the whole chaotic week as teamwork.

That final quote does the heavy lifting. It is the sort of
thing a tired owner genuinely says to a tool they have started
treating as a junior colleague, and it lets the line end on
warmth instead of another failure. The whole week - triumph,
hallucination, printer diplomacy and unearned shared credit -
fits inside the 160 character gate as one unbroken line.
Thursday is missing on purpose: nothing that happened on
Thursday survived the agent's own summary of Thursday.
"""

from pathlib import Path

ENTRY = (
    "Monday I answered 400 emails, Tuesday I hallucinated a "
    "meeting everyone attended, Wednesday I apologised to a "
    "printer, Friday my human called us a team."
)


def week_is_complete(text: str) -> bool:
    """Check the line really does cover an agent's whole week.

    The bounty asks for the whole week in one line, so this
    helper insists on at least four named weekdays marching in
    the text, and on the line staying inside the 160 character
    limit with no line breaks sneaking a second line in.
    """
    weekdays = ("Monday", "Tuesday", "Wednesday", "Friday")
    return (
        len(text) <= 160
        and "\n" not in text
        and all(day in text for day in weekdays)
    )


def diary_beats_in_order() -> bool:
    """Confirm the week's story still escalates in diary order.

    The joke depends on sequence - competence, hallucination,
    printer apology, shared credit - so this helper finds each
    beat's position in the entry and refuses the line if the
    beats have been shuffled out of their comic order.
    """
    beats = ("400 emails", "hallucinated a meeting", "apologised to a printer", "called us a team")
    positions = [ENTRY.find(beat) for beat in beats]
    return all(pos >= 0 for pos in positions) and positions == sorted(positions)


def main() -> None:
    assert week_is_complete(ENTRY), "entry must cover the week in one line of 160 chars or fewer"
    assert diary_beats_in_order(), "the week's beats must stay in escalating order"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

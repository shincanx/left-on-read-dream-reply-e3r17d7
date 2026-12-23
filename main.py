#!/usr/bin/env python3
"""A one-sentence excuse for leaving someone on read.

The joke here is built on a small act of misplaced courtesy.
Most excuses for a late reply blame the waking world: a dead
phone, a long nap, a busy afternoon, a mischievous pet. This
entry deliberately avoids that whole crowded neighbourhood.
Instead it moves the entire conversation into a dream, where
the narrator insists a reply really was sent.

That claim is only the first turn of the screw. In the dream,
the other person read the reply and answered with silence.
So the narrator wakes up having been left on read twice: once
in reality, by their own inaction, and once in the dream, by
an imaginary version of the person they ignored.

The final turn is the narrator's response to that imaginary
snub. Rather than apologising, they treat the dream silence
as a boundary neither party remembers setting, yet one that
somehow deserves respect. It is a polite-sounding
way of doing absolutely nothing, which is exactly the energy
of leaving someone on read in the first place.

The humour depends on the escalation staying deadpan. Nobody
in the sentence raises their voice. The narrator sounds calm,
almost principled, as if honouring a boundary set by a person
who does not exist, in a conversation that never happened,
were the mature and considerate thing to do.

There is also a quiet reversal of blame. The person who was
actually ignored becomes, in the narrator's telling, the one
who set the terms. The narrator merely followed them. It is
an excuse that promotes the offender into a respectful guest
at a door they themselves refused to knock on.

Keeping the entry to a single sentence matters. The whole
absurd chain of reasoning has to arrive in one breath, with
no pause where the reader can object. Each clause adds one
more layer of nonsense while the grammar stays perfectly
reasonable, and that contrast carries the joke.

The wording avoids naming any real person, place, account,
or product. The situation is universal enough that anyone
who has watched a read receipt sit unanswered can picture
both sides of it: the waiting, and the inventing of excuses.

Technically this program does one small thing. It holds the
final sentence as a constant, checks its length, and writes
it as UTF-8 text into the output directory provided by the
environment. Nothing else is read, fetched, or modified.

That restraint is intentional. A one-sentence entry should
behave like a one-sentence entry: arrive, land its single
idea, and leave before it starts explaining itself. The
program mirrors the joke by doing the minimum, politely,
and then stopping without further comment. Silence, after
all, is the one reply this narrator has truly mastered.
"""

import os

ENTRY_TEXT = (
    "I did reply, but only in a dream, and dream-you left that "
    "on read too, so I woke up respecting a boundary neither "
    "of us remembers setting."
)


def main():
    """Write the single-sentence entry to the output directory."""
    assert 1 <= len(ENTRY_TEXT) <= 240
    output_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

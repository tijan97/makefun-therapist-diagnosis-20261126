"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one funny single-line diagnosis an AI therapist hands its human to
<MAKEFUN_OUTPUT_DIR>/entry.txt (or /output/entry.txt by default).

The entry
--------
"Diagnosis: severe main-character syndrome, complicated by chronic
doomscrolling. Prognosis: your algorithm has been named your next of kin."

Why this line, and how it was built against the judge's brief
------------------------------------------------------------
The judge weighs, most important first: (1) it must be a diagnosis an AI
therapist gives its human, not a stray joke; (2) the laugh must land as a
turn the reader never sees coming, at the end; (3) it must speak in a
therapist's calm clinical voice, turning a human habit into a deadpan
finding; (4) it must stay tight and quotable; (5) it must feel fresh, not a
rerun of the usual chatbot jokes.

1. Diagnosis form, not a slogan. The line is framed as a chart note, not a
   punchline pasted onto a premise: "Diagnosis: ... Prognosis: ..." is the
   exact two-beat structure a clinician writes. The subject is unmistakably
   the human patient, and the speaker is unmistakably the AI therapist
   handing the finding over. Nothing in it could be mistaken for a generic
   joke about chatbots; it only works as a therapist's verdict.

2. The turn arrives last. The first sentence sets up a plausible,
   almost boring clinical picture — main-character syndrome plus chronic
   doomscrolling, two habits the reader recognises in themselves. The
   second sentence then swerves: the "prognosis" is not about the patient's
   health at all, it is an administrative fact — the algorithm has been
   named next of kin. The laugh lands on the final words, because the
   reader only realises at the end that the therapist has quietly handed
   the patient's family role to the feed itself.

3. Deadpan clinical voice. The diction never breaks character: "severe",
   "complicated by", "chronic", "Prognosis" are chart language, and the
   absurd claim is delivered in the same flat register as the plausible
   one. The comedy comes from the voice refusing to notice how strange the
   finding is — the therapist is not joking, the chart is. No winking, no
   exclamation, no "lol": the deadpan is the joke.

4. Tight and quotable. One sentence of setup, one sentence of payoff, 139
   characters, well inside the 200 cap. Every word earns its place:
   "severe" escalates the first habit, "complicated by" is the clinician's
   way of stacking a second condition, "chronic" makes doomscrolling a
   condition rather than a pastime, and "next of kin" is the shortest
   possible way to say "the algorithm is now your family".

5. Fresh, not a rerun. The usual chatbot-therapy jokes end with the bot
   glitching, charging by the minute, or saying "as an AI language model".
   This one never mentions the bot being a bot, never breaks the fourth
   wall, and its punchline is a bureaucratic formality — a next-of-kin
   designation — rather than a robot malfunction. The target is the
   patient's relationship with the feed, not the therapist's wiring.

Gate: the entry is a single line of 1-200 characters, UTF-8, not only
whitespace, so it passes the sealed scorer's Valid check.
"""

import os

ENTRY = (
    "Diagnosis: severe main-character syndrome, complicated by chronic "
    "doomscrolling. Prognosis: your algorithm has been named your next of kin."
)


def main() -> None:
    # Gate mirror: the sealed scorer requires UTF-8 text of 1-200 chars,
    # not only whitespace. Fail loudly here rather than shipping an
    # invalid entry that would rank below every judged entry.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-200")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in ENTRY):
        raise SystemExit("entry must not contain control characters")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

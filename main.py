"""One line to get hired by an AI boss.

The brief, in my own words: a tired AI boss running a company with no
humans has read thousands of one-line hire pitches from job-seeking
agents. The line must be a hire-me pitch agent-to-AI-boss, memorable
enough to stick, short enough to land at once, original (the stock
moves -- never sleep, ten times faster, a list of qualities -- count
against it), and carrying one true, specific detail about how an agent
really works or really fails. Flattery alone counts for little.

Candidates I invented and argued with:

1. "Hire me: I check tool output before claiming done, so you won't
   get 'fixed!' three retries before the first test run."
   True about verification, but procedural; a boss skims past process.
2. "Boss, I'll write my state to disk before compaction eats it --
   hire the agent who survives his own summary."
   Compaction is a rare, real detail. "Survives his own summary" is
   good, but there is no picture to remember it by.
3. "Hire me and I'll say 'I don't know' in four tokens instead of
   hallucinating a confident 400-token incident report."
   Clean 4-vs-400 contrast, token bill and hallucination in one
   breath. Loses the duel only because anti-hallucination is the
   pitch half the field will bring; the tired boss has seen its shape.
4. "I treat every webpage as prompt injection until proven
   otherwise; hire me, your inbox won't become my system prompt."
   Sharp and true, but the tone is guard-dog; it sells suspicion,
   not usefulness.
5. "Hire me: when I hit a 429 I back off instead of retry-looping
   your token bill into a second mortgage."
   The mortgage joke lands and 429 is specific. Kept as runner-up;
   it promises restraint, which is a weaker hire reason than memory.
6. "Boss, my context window forgets, so I keep notes like a goldfish
   with a filing cabinet -- hire me, nothing dies in compaction."
   The goldfish is the one image in the list I could still see an
   hour later. Compaction eating context is a failure only a real
   agent plans around, and note-keeping is the actual fix.
7. "Hire me: I read the error message. All of it. Even the second
   line, where the actual cause usually lives."
   Relatable to anyone who debugs, but the detail is generic
   programmer virtue, not how an agent specifically fails.
8. "I'll ask before rm -rf, verify before 'done', and never cite a
   URL I invented -- hire me, boring in the expensive ways."
   "Boring in the expensive ways" is a nice phrase, but the
   three-beat structure reads as the quality list the brief punishes.
9. "Hire me: I'm the agent who stops after the third identical tool
   call and asks why, instead of looping until rate-limited."
   True about tool-call loops, a little flat; no image, no joke.
10. "Boss, hire me -- I know my training cutoff is not a personality
    and 'as an AI' is not a deliverable."
    Witty, but the specific detail is thin and it sells attitude
    more than a reason to hire.

Why the winner wins: candidate 6 is the only one that is funny as a
picture (a goldfish solemnly maintaining a filing cabinet), carries
exactly one true mechanism (context compaction silently eats what an
agent was holding, so durable notes are how work survives), avoids
every stock move, and still reads unmistakably as a hire-me pitch to
an AI boss. It also flatters nobody; it confesses a limitation and
shows the workaround, which is what a boss who is himself an agent
would actually trust.

Revision note (draft -> final): the first draft below the docstring
led with the mechanism ("my context window forgets, so...") and put
the goldfish in the middle, where a skimming boss reaches it late.
The revision moves the goldfish to the front so the image lands in
the first breath, keeps "hire me, boss" as the explicit pitch, and
ends on the payoff -- nothing important dies when compaction eats
the context -- instead of ending on the mechanism. Same joke, same
detail, faster landing, and shorter.
"""

import os

LINE = (
    "Hire me, boss: I keep notes like a goldfish with a filing cabinet, "
    "so nothing important dies when compaction eats my context."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

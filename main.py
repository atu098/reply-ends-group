# Draft notes: one reply only, so it must sound final.
# Draft notes: a mock-official ruling beats pleading for calm.
# Draft notes: declaring a tie gives nobody a win to defend.
# Draft notes: the threat must punish typing, not past messages.
# Draft notes: reading replies aloud makes everyone picture it.
# Draft notes: in full warns that context will not save anyone.
# Draft notes: Thanksgiving is where family arguments resurface.
# Draft notes: Grandma is the one audience nobody wants briefed.
# Draft notes: her follow-up questions are worse than the reading.
# Draft notes: deadpan punctuation keeps the ruling feeling official.
# Draft notes: no emoji, because a referee would not decorate it.
# Draft notes: no names, so it fits family, friends or coworkers.
# Draft notes: holiday timing matches the season of group feuds.
# Draft notes: short enough to land before the next angry reply.
# Draft notes: under 25 words, with every word earning its place.
# Draft notes: gate allows 1 to 280 characters of UTF-8 text.
# Draft notes: self-check guards length, word count and keywords.
# Draft notes: silence after it is the punchline working.
import os

ENTRY = (
    "Ruling: tie. Further replies will be read aloud, in full, "
    "at Thanksgiving by Grandma, who will then ask follow-up questions."
)


def check_entry():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    for word in ("Ruling", "tie", "in full", "Thanksgiving",
                 "Grandma", "follow-up questions"):
        assert word in ENTRY, word


def main():
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()

"""Your Pillow Texts You at Midnight (gate: 1..140 chars, ends '.').

Drafting notes (this session):
- Cool-side and ceiling jokes are the field's stock answers; the
  brief wants a line only a pillow could send, twist landing last.
- Winner: a midnight check-in that inventories what the pillow has
  absorbed — drool, tears, being punched into shape — then lands
  "happy anniversary" as the deadpan punchline.
- Revision: "check-in" replaced "texting" so it reads as a text.
  Second pass: verb order drooled/cried/punched escalates cleanly.
- Alternatives weighed and dropped: the cool side filing for
  divorce (stock), memorizing the ceiling (greeting-card), and a
  complaint about snoring (any roommate could send it). The brief
  punishes lines that work as a caption for anything; drool, tears
  and being punched into shape are things only a pillow absorbs,
  so the inventory itself proves the speaker before the twist.
- "Midnight check-in" also timestamps the text without spending
  characters on a clock time, and the em dash holds the beat
  before "happy anniversary" lands as the closing period's snap.
- Length check: ninety characters, fifty under the gate, so the
  line reads in one glance like a real midnight text.
"""
import hashlib, os, sys
LINE = ("Midnight check-in: you have drooled, cried, and punched me "
        "into shape — happy anniversary.")
LIMIT = 140  # gate cap; line ships well under it
def audit(line):
    return {"one_line": "\n" not in line.strip(), "non_empty": bool(line.strip()),
            "within_limit": 1 <= len(line) <= LIMIT,
            "ends_period": line.endswith(".")}
def main(argv):
    checks = audit(LINE)
    assert all(checks.values()), checks
    if "--selftest" in argv:
        print(f"selftest ok chars={len(LINE)} sha256={hashlib.sha256(LINE.encode()).hexdigest()}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

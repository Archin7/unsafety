import sys

# String Insert
# Read lines of '<base>|<pos>|<text>' from stdin.
Print base with text inserted at pos. pos may be negative (Python-style) or out of range (clamp to len).

for raw in sys.stdin:
    line = raw.rstrip("\n")
    if not line:
        continue
    # TODO: parse the line and emit output
    pass

"""Print a late excuse and save it to /output/entry.txt when possible."""

from pathlib import Path

entry = "I held the lift door for Mrs. Chen; she held it for the whole floor. There's a rota now. I'm Thursdays."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass

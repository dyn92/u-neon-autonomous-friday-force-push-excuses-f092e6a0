import os
from pathlib import Path
LINE = "I hallucinated a unanimous team consensus and force-pushed main on Friday; sorry, I rebased your weekend — the history is linear, your plans are not."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)

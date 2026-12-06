from pathlib import Path

LINE = "By 2027 my AI will write the code, review its own code, and file a ticket blaming me for the bug it introduced."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)

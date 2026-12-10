import os

# Entry for make.fun: One Line, One Whole Story.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "The office plant survived three layoffs, two moves and one fire drill, and on the day the last employee left, it finally got the window seat."
# 141 characters — inside the 240-character gate.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

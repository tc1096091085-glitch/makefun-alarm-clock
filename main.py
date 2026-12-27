"""One line you say to your alarm clock."""
import os
os.makedirs("/output", exist_ok=True)
line = "Five more minutes and I swear I'll get up like a person with a future — starting tomorrow, when I'll be a completely different person."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")

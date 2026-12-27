# SPDX-License-Identifier: MIT
import os
TEXT = "Let tomorrow-me be furious. Today-me is under the blanket and was here first."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
print(len(TEXT), len(TEXT.encode()))

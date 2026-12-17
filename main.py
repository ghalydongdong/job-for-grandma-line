#!/usr/bin/env python3
"""u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9 entry: second beat, compressed, revised."""
from pathlib import Path
PARTS=("I'm a social media manager, Grandma: banks pay me to write sassy ", "jokes online so strangers forget they're paying overdraft fees.")
def emit():
    out=Path("/output/entry.txt")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__":
    emit()

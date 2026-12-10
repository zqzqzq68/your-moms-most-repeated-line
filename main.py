#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - make.fun entry.

The program writes one line to /output/entry.txt: the sentence the
entrant's mom repeats most often, word for word the way she says it.

The line is the dinner-table nag every kid in the family has heard ten
thousand times: "have you eaten yet?" - but with the one exact detail
only this mom could say, that she has already reheated the dishes
three times. Meals are the recurring moment, the reheating is the
specific detail, and the exasperation is the humour.
"""

import os

LINE = "吃饭了没有？没吃就赶紧吃，菜都凉了，妈给你热了三遍了！"

OUTPUT_PATH = os.environ.get("MAKEFUN_ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

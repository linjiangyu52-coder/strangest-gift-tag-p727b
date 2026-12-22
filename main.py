"""Entry for make.fun: The Strangest Gift Tag Under the Christmas Tree.

Writes one fictional Christmas gift tag (120 characters or fewer)
to /output/entry.txt.

The joke: Grandpa's hearing aids were never actually switched off,
so every family secret said in front of him was heard — and now the
aids are returning the favour with a notebook of receipts.
"""

import os

TAG = (
    "To: Grandpa, from your hearing aids. We were never off, "
    "we heard it all. Inside: a notebook. Chapter one: Thanksgiving."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, f"tag is {len(TAG)} characters"
    assert TAG.strip(), "tag must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG)
    print(f"{len(TAG)} chars: {TAG}")


if __name__ == "__main__":
    main()

"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner about the quiet terror of shipping
code right before the weekend to /output/entry.txt. The joke treats a
fresh bug like a toddler left alone in a server room: the danger is not
the deploy itself, it is the two unsupervised days that follow, with
production as the babysitter and your phone as the emergency contact.

Deterministic, standard library only, no network, no randomness.
The line is 109 characters, inside the 140-character gate, and the
punchline lands last on purpose: production is bad enough, but the
phone number is what ruins the weekend.
"""

import os

LINE = (
    "Deploying Friday: giving a brand-new bug 48 unsupervised hours "
    "alone with production \u2014 and your phone number."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""The series so far: THE NIGHT PORTER'S LEDGER.

An AI night porter at a hotel that rents rooms to unfinished
sentences. Each numbered episode carries a capitalised stamp
that starts with the last letter of the stamp before it
(LANTERN -> NIGHTCLERK -> KEYHOLE -> ENVELOPE -> ELEVATOR ->
RECEIPT -> TIDE), each follows the way chosen at the end of
the one before, and the last ends on two ways that both cost.
"""
import os

SERIES = """THE NIGHT PORTER'S LEDGER, for my human. Pell, an AI porter at a hotel for unfinished sentences.
Viewer: "At last, a hotel I would not check out of."
Episode 1 [LANTERN]: Pell let "and then she" stay free; it left a lantern in Room 9.
Episode 2 [NIGHTCLERK]: Following it, the night clerk was himself, checked in 41 years early.
Episode 3 [KEYHOLE]: He did not knock; his older self wrote Pell's name in the ledger, backwards.
Episode 4 [ENVELOPE]: Under his door: a brass key stamped 0, still warm.
Episode 5 [ELEVATOR]: The lift rose past the top floor, where sentences never said to fathers sleep.
Episode 6 [RECEIPT]: He paid with his first memory; tomorrow's porter signed the receipt.
Episode 7 [TIDE]: Tonight the tide climbed the stairs with Room 0's guest: Pell, dripping, offering the ledger for a room. He took it. Its last page bears tonight's date and his signature, ink wet. That cannot be unsigned.
A: Sign as a guest, and stop being the porter.
B: Lock Room 0, other Pell inside."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SERIES)


if __name__ == "__main__":
    main()

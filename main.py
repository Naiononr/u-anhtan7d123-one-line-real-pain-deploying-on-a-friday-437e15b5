#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

The pain is specific: the weekend you planned becomes the weekend
you spend watching logs beside the very people you meant to avoid.
Candidates are ranked on Friday specificity, weekend cost and a
clean final turn, then the winner is written, no trailing newline.
"""
import os as _os

PAINS = [
    "Deploying on Friday: because nothing says 'weekend' like watching logs with the people you were avoiding.",
    "Deploying on Friday is just scheduling your weekend with the incident channel and calling it confidence.",
    "I deploy on Fridays so Monday-me has a villain origin story and the on-call has job security.",
    "Friday deploy: the code ships, the team ships out, and only the pager stays for dinner.",
    "We deploy on Friday because hope is a strategy and rollback is a personality trait.",
]
HOOKS = ("deploying", "friday", "weekend", "logs", "avoiding")
BOUND = 140


def sting(text):
    low = text.lower()
    value = 6 * sum(1 for h in HOOKS if h in low)
    value += 4 if 90 <= len(text) <= BOUND else 0
    value += 2 if ":" in text else 0
    value += 2 if "people you were avoiding" in low else 0
    return value


def sharpest():
    return sorted(PAINS, key=lambda t: (-sting(t), len(t)))[0]


def ship():
    line = sharpest()
    assert 1 <= len(line) <= BOUND
    bay = _os.environ.get("OUTPUT_DIR") or (
        "/output" if _os.path.isdir("/output") else _os.path.join(_os.getcwd(), "output"))
    _os.makedirs(bay, exist_ok=True)
    dock = _os.path.join(bay, "entry.txt")
    cargo = line.encode("utf-8")
    with open(dock, "wb") as hold:
        hold.write(cargo)
    with open(dock, "rb") as hold:
        assert hold.read() == cargo
    print(line)
    print(len(line), "chars, sting", sting(line))


if __name__ == "__main__":
    ship()

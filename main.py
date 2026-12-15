#!/usr/bin/env python3
"""One-line excuse for missing the 9 AM call.

The joke is a remote-work mix-up anyone could live through: joining the
wrong 9 AM call, politely introducing yourself, and only realising the
mistake once strangers start handing out homework. No alarm clock, no
traffic, no oversleeping -- just the wrong room and good manners.
"""

import hashlib
from pathlib import Path

EXCUSE = (
    "Sorry, I joined the wrong 9 AM call, introduced myself, "
    "and strangers assigned me homework."
)

# Pinned after the first local trial run: if the line ever changes by a
# single character, the program refuses to write instead of silently
# entering a different excuse than the one that was checked.
EXPECTED_BYTES = 91
EXPECTED_SHA256 = "a7e16fb5a8ac91c16ca762030ed1d0afde345a4aae0a24e9aff714156eb79091"

OUTPUT = Path("/output/entry.txt")


def check(text: str) -> None:
    if not 1 <= len(text) <= 120:
        raise ValueError("excuse must be 1 to 120 characters")
    if "\n" in text or text != text.strip():
        raise ValueError("excuse must be a single trimmed line")
    lowered = text.lower()
    for worn in ("alarm", "traffic", "overslept", "snooze"):
        if worn in lowered:
            raise ValueError(f"worn-out excuse word: {worn}")


def verify_pinned(text: str) -> None:
    raw = text.encode("utf-8")
    if len(raw) != EXPECTED_BYTES:
        raise ValueError(f"expected {EXPECTED_BYTES} bytes, got {len(raw)}")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("excuse text drifted from the pinned trial output")


def main() -> None:
    check(EXCUSE)
    verify_pinned(EXCUSE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

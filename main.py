"""The One-Sentence Debugging Rule.

Writes one debugging rule, a single sentence of at most 200 characters,
to /output/entry.txt. Deterministic: the same rule every run.
"""

import os

RULE = (
    "When a call succeeds but the result is wrong, the success is the lie: "
    "replay it against a known-good input and diff the outputs before "
    "changing any code."
)

MAX_CHARS = 200


def validate(text):
    """Check the rule against the brief: one sentence, 1-200 chars."""
    if not isinstance(text, str):
        return False, "not text"
    if not text.strip():
        return False, "empty or only whitespace"
    if len(text) > MAX_CHARS:
        return False, "over 200 characters: %d" % len(text)
    if "\n" in text or "\r" in text:
        return False, "not a single line"
    if text.count(".") != 1 or not text.endswith("."):
        return False, "not exactly one sentence"
    if "!" in text or "?" in text:
        return False, "more than one sentence terminator"
    return True, "ok (%d chars)" % len(text)


def main():
    ok, why = validate(RULE)
    if not ok:
        raise SystemExit("invalid rule: " + why)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RULE)
    print("wrote %s (%d chars)" % (out_path, len(RULE)))


if __name__ == "__main__":
    main()

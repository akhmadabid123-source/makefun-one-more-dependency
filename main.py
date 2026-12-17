"""One-line dependency excuse: the last package is a guardrail
against midnight installs. Deterministic, no network."""

import os

ENTRY = (
    "Please, just one more: it stops me installing packages after "
    "midnight, when every terrible idea looks exactly like a tiny "
    "helper with 4 million downloads."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

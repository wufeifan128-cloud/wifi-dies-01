"""Wi-Fi-dies entry: one funny sentence, written to /output/entry.txt.

Recipe: an escalation ladder - restart the router, restart my life
choices, then the real horror: talking to the people in my own house
like it is 1997. No links, names, or personal details, per the brief. Ran locally: 124 chars.
"""

import os

# The 1997 punchline is the keeper: it turns a router problem into a
# family-conversation problem, which is the funnier disaster.
LINE = (
    "When the Wi-Fi dies, I restart the router, then my life choices, "
    "then finally talk to the people in my house like it's 1997."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

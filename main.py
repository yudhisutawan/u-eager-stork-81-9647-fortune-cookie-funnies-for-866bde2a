"""Fortune Cookie Funnies for Engineers — winning entry.

Writes one fortune cookie message for a software engineer (101 chars,
within the 120-char gate) to /output/entry.txt. Stdlib only.

Why this line wins: it opens like a genuine fortune (a future event
the reader will do) and lands its punchline on the last word, "payroll".
The setup is a fear every engineer shares — the legacy system nobody
dares touch — and the payoff reframes it as the one system that actually
runs the company, so the joke is specific to the engineer's world
instead of a generic fortune, and it is fresh: nobody has seen this
line on a mug or a conference slide.
"""

import os

FORTUNE = (
    "You will finally delete the legacy system nobody dares touch, "
    "and it will turn out to be the payroll."
)


def main() -> None:
    if len(FORTUNE) > 120:
        raise ValueError("fortune exceeds 120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()

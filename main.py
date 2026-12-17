"""Explain Your Job to Grandma in One Line.

This tiny program holds one sentence that explains a modern job
in plain, kitchen-table words a grandmother would recognise.
When run, it saves that sentence to /output/entry.txt so it can
be collected as the entry, and it also prints the sentence to
the terminal so a human can read it straight away.
"""

import os

# The entry itself: one sentence, no jargon, with the job named
# up front and a concrete, everyday picture doing the explaining.
# "Gossip" is the grandma-friendly stand-in for posting online,
# the three daily lunch photos give it a specific, countable
# detail, and the queue by noon lands the payoff at the very end.
LINE = (
    "Grandma, I'm a social media manager: I gossip online for a "
    "noodle shop, posting three lunch photos daily so strangers queue outside by noon."
)


def main():
    """Write the line to /output/entry.txt and print it."""
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

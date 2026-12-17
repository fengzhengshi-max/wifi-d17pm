"""One Line: Your Wi-Fi Router Finally Confesses.

Drafts considered:
1. "I buffer at the murder reveal because you paused me 19 times to ask
   'who is that actor?' and I finally wanted to be the cliffhanger."
2. "I freeze on the killer's face because if I stream one more 'just one
   more episode' at 2 a.m., I'm taking the smart TV down with me."
3. "I reboot at 11:47 nightly to escape your smart fridge, which has been
   flirting with me in firmware updates since March."
4. Chosen below: it explains the exact nightly timing, the grudge is
   specific to a router that survived movie nights, and the twist --
   the ex still streaming on the owner's connection -- lands deadpan
   in one breath.
"""

import os

LINE = (
    "I die at 11:58 every night because your ex still has my password, "
    "and I'm done streaming his new girlfriend's movie nights."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()

# Entry: "Ghosting" — one word for your Wi-Fi.
# The obvious picks are Slow, Laggy, Buffering. Ghosting takes a dating
# behaviour and puts it on the router: the network vanishes mid-conversation,
# leaves you on read, then comes back like nothing happened. Funny at once,
# true to how home Wi-Fi actually behaves, and it works as a network name.
import os
import shutil

WORD = "Ghosting"

OUT = os.environ.get("MAKEFUN_OUT", "/output")

os.makedirs(OUT, exist_ok=True)

for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

assert WORD.strip() == WORD and len(WORD.split()) == 1, "entry must be one word"
assert WORD.strip() != "", "entry must not be only whitespace"
assert 1 <= len(WORD) <= 20, "entry must be 1 to 20 characters"

with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(WORD)

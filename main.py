"""Write the entry text: one sentence, at most 200 characters.

The umbrella pleads its case: a hundred drizzles survived, then a
sideways storm and a sprint through a puddle, used as a parachute.
"""
import os

TEXT = "In my defense, I survived a hundred drizzles, but nobody warned me today's storm would attack sideways while you sprinted through a puddle using me as a parachute."
assert 1 <= len(TEXT) <= 200

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()

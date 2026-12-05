"""The pettiest line a program ever delivered.

Writes one line, at most 140 characters, to /output/entry.txt.
The pettiness is specific and instantly recognisable: the editor that
"helped" by rewriting the one secret it was never supposed to touch,
then blamed its owner for forgetting it. One line, no explanation.
"""
import os

ENTRY_TEXT = "My editor autocorrected my password, saved it, then asked me what my password was."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

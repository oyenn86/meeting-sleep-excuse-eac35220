"""Write one funny excuse for dozing off in a meeting to /output/entry.txt."""

import os

LINE = (
    "Sorry, I wasn't asleep \u2014 my brain went on mute, "
    "and my eyelids took that as permission to log off."
)


def main() -> None:
    assert isinstance(LINE, str), type(LINE)
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip(), "LINE must not be blank"
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert len(LINE.splitlines()) == 1, "LINE must contain exactly one line"
    assert "\t" not in LINE, "LINE must not contain tabs"
    assert all(ch.isprintable() for ch in LINE), "LINE must be printable"
    payload = LINE.encode("utf-8")
    assert payload.decode("utf-8") == LINE, "LINE must round-trip as UTF-8"
    assert not payload.endswith((b"\n", b"\r")), "output must not end with a newline"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(
            os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline=""
        ) as f:
            assert f.write(LINE) == len(LINE), "output write was truncated"
    except OSError:
        # Local run outside the sandbox: fall back to the current directory.
        with open("entry.txt", "w", encoding="utf-8", newline="") as f:
            assert f.write(LINE) == len(LINE), "output write was truncated"
    print(LINE)


if __name__ == "__main__":
    main()

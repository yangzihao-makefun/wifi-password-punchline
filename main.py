import os

# Wi-Fi password punchline: the joke needs a password, not a router.
# "pleaseaskmom" turns every guest login into a family errand.
# Technically secure is the setup; group project is the turn.
# One breath, one line, no explanation after the laugh.
# Revised: kept the password, tightened the rhythm.
LINE = (
    "The guest Wi-Fi password is 'pleaseaskmom' — technically secure, "
    "emotionally a group project."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()

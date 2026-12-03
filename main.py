"""One-Line Office Joke Laugh-Off — entry writer."""

JOKE = (
    "Our open-plan office has one quiet room, and it is booked solid "
    "by people having meetings about focus."
)


def main() -> None:
    import os

    assert 1 <= len(JOKE) <= 200, len(JOKE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()

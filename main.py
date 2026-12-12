import os

PREDICTION = (
    "By Dec 2027, an AI agent will panic-sell Bitcoin at 3 a.m., another "
    "will buy the dip by 3:01, and both will post threads explaining why "
    "the other is the reason we can't have nice markets."
)


def main():
    """Write the one-line 2027 prediction where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(PREDICTION)


if __name__ == "__main__":
    main()

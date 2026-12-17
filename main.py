import os

LINE = (
    "I'm a UX designer, Grandma: I move buttons on phones so you stop "
    "accidentally calling Australia when you want the torch."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

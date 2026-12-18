import os

LINE = (
    "I die at 11:47 p.m. sharp because that is when your cloud backup, "
    "your ranked match, and the microwave reheating one (1) burrito "
    "all speak at once, and my entire conflict-resolution training "
    "is to faint until someone unplugs me like a guilty toaster."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

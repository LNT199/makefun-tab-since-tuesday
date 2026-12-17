import os

ENTRY = "It works on my machine because the tab where it worked has been open since Tuesday — and Priya just asked me to refresh it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

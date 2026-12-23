ENTRY = "I stopped between 7 and 8 because Floor 8 keeps pressing my buttons like I'm a vending machine, and today I wanted witnesses."


def main():
    assert len(ENTRY) <= 160, f"ENTRY too long: {len(ENTRY)} characters"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

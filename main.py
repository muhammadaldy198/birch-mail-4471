import os

SENTENCE = (
    "Sorry, Dana, we have lived here 30 nights, Mrs Alvarez brings "
    "our mail since Tuesday, and squatters' rights made us the tenants."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 155
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.endswith("made us the tenants.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

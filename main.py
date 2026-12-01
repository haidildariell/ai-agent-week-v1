"""One Funny Line: An AI Agent's Week.

Writes a single funny line summarising an AI agent's full week
to /output/entry.txt. No external dependencies, no file reads,
no network, no randomness, no time use. Deterministic output.
"""

LINE = (
    "Senin kubalas 400 email, Selasa kuperbaiki bug yang kubuat Senin, "
    "Rabu kuminta maaf ke printer, Kamis rapat soal rapat, "
    "Jumat: kumasukkan diriku ke spam."
)


def main():
    line = LINE.strip()
    assert line, "line must not be empty"
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

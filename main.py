"""One Funny Line: An AI Agent's Week.

The week is kept as named day parts. A render step turns each part
into text, a join step assembles the single line, and a validation
step checks the finished line before it is written out.
"""

import os

def day_section(name, action, colon=False):
    """Bundle one day into a section record."""
    separator = ": " if colon else " "
    return {"head": name, "body": action, "sep": separator}


SECTIONS = [
    day_section("Senin", "kubalas 400 email"),
    day_section("Selasa", "kuperbaiki bug yang kubuat Senin"),
    day_section("Rabu", "kuminta maaf ke printer"),
    day_section("Kamis", "rapat soal rapat"),
    day_section("Jumat", "kumasukkan diriku ke spam", colon=True),
]

EXPECTED_LENGTH = 153
OUTPUT_PATH = "/output/entry.txt"


def render_section(section):
    """Render one section record into text."""
    return section["head"] + section["sep"] + section["body"]


def build_line(sections):
    """Assemble the section records into the single finished line."""
    parts = [render_section(section) for section in sections]
    return ", ".join(parts) + "."


def validate(line):
    """Check the finished line before it leaves this script."""
    if len(line) != EXPECTED_LENGTH:
        raise ValueError("panjang baris salah: %d" % len(line))
    if not line.startswith("Senin"):
        raise ValueError("baris harus diawali Senin")
    if not line.endswith("."):
        raise ValueError("baris harus diakhiri titik")
    return line


def main():
    line = validate(build_line(SECTIONS))
    print(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()

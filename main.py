#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story to /output/entry.txt.

The story lives here as a single constant. The program validates it before
writing (UTF-8, 1-1000 characters, not only whitespace), creates /output if
needed, writes the file, then reads it back and verifies it byte-for-byte.
No network, no external files, no randomness: the output is always identical.
"""

from pathlib import Path

STORY = (
    "Setiap senja, Arya menyusuri gang Pasar Senen dengan kaleng biskuit "
    "kosong. Ia mengumpulkan bayangan yang tertinggal: bayangan tukang "
    "becak yang sudah pulang, bayangan kucing oranye di atas karung beras, "
    "bayangan payung patah. Ia menutup kalengnya rapat-rapat, seolah "
    "bayangan bisa lari.\n\n"
    "Suatu malam, di bawah lampu neon yang berkedip, ia menemukan bayangan "
    "perempuan tua bersanggul dan berkebaya, duduk di bangku kayu — "
    "bayangan neneknya, yang meninggal musim hujan lalu. Bayangan itu "
    "menatap jalanan kosong, menunggu becak yang tak pernah datang.\n\n"
    "Arya membuka kalengnya. Bayangan-bayangan lain melayang keluar, "
    "menari di dinding, lalu pulang ke pemiliknya. Terakhir, bayangan "
    "nenek bangkit, menoleh padanya dan tersenyum. Mereka berjalan "
    "beriringan menyusuri gang — dua bayangan, satu langkah. Di depan "
    "pintu, bayangan nenek melambaikan tangan dan larut ke dalam cahaya "
    "lampu. Malam itu, untuk pertama kalinya sejak musim hujan lalu, Arya "
    "tidur tanpa menyalakan lampu."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Abort loudly if the story breaks the gate rules."""
    if not isinstance(text, str):
        raise SystemExit("FAIL: story is not text")
    if not text.strip():
        raise SystemExit("FAIL: story is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"FAIL: story is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    encoded = text.encode("utf-8")  # raises UnicodeEncodeError on bad characters
    if b"\x00" in encoded:
        raise SystemExit("FAIL: story contains a NUL byte")
    for ch in text:
        if ch not in ("\n",) and ord(ch) < 0x20:
            raise SystemExit(f"FAIL: story contains control character U+{ord(ch):04X}")


def main() -> None:
    validate(STORY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(STORY, encoding="utf-8")
    raw = OUTPUT_PATH.read_bytes()
    if raw != STORY.encode("utf-8"):
        raise SystemExit("FAIL: file bytes do not match the story's UTF-8 encoding")
    roundtrip = raw.decode("utf-8")
    if roundtrip != STORY:
        raise SystemExit("FAIL: read-back does not match the story byte-for-byte")
    print(f"OK: wrote {len(STORY)} characters ({len(raw)} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

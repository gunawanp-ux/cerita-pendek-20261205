"""Cerita Pendek Terbaik untuk Animasi AI — make.fun entry.

Writes one original Indonesian short story to /output/entry.txt:
at most 1000 characters, emotional, and easy to visualise as AI
animation — a mountain village, one paper lantern, a storm, and a
girl who keeps a promise to her grandmother.

Entry for make.fun bounty
u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.
"""

import os

ENTRY = (
    "Setiap malam, Nara menggantung lentera kertas di jendela rumahnya "
    "di lereng gunung. Lentera itu hadiah terakhir neneknya, yang "
    "berpesan: \"Selama cahayanya menyala, nenek selalu pulang.\" Suatu "
    "malam badai memadamkan semua lentera desa, kecuali milik Nara yang "
    "ia lindungi dengan kedua tangannya. Di tengah hujan, Nara berlari "
    "dari rumah ke rumah, menyalakan kembali lentera yang padam satu "
    "demi satu. Penduduk desa mengikuti cahaya kecil itu pulang. Sejak "
    "malam itu, Nara tahu: cahaya bukan soal seberapa terang, tapi "
    "seberapa berani ia dijaga. Keesokan paginya, seluruh desa "
    "menggantung lentera di jendela masing-masing — dan dari langit, "
    "nenek tersenyum."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()

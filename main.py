#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Menulis satu cerita pendek orisinal berbahasa Indonesia ke
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only.
"""

import os
import sys

STORY = (
    "Pak Darno memperbaiki payung di kios kecil di ujung gang. "
    "Tiga puluh tahun tangannya menambal kain sobek dan mengganti tulang patah, "
    "tapi tidak pernah sekalipun ia memperbaiki payungnya sendiri.\n\n"
    "Sore itu seorang perempuan muda datang membawa payung merah yang tidak bisa menutup. "
    "\"Punya Ibu,\" katanya. \"Sejak beliau pergi, payung ini tidak mau menutup.\"\n\n"
    "Pak Darno membalik payung itu. Di gagangnya terukir satu nama: Ratna. "
    "Tangannya berhenti. Ratna adalah nama istrinya. "
    "Payung merah ini dulu ia hadiahkan pada hujan pertama setelah mereka menikah.\n\n"
    "Ia membuka payung itu lebar-lebar. Butir-butir hujan yang tersimpan di dalamnya "
    "selama bertahun-tahun naik kembali ke langit, satu demi satu, "
    "seperti kenangan yang akhirnya pulang.\n\n"
    "Perempuan itu menatapnya lama. \"Ayah?\"\n\n"
    "Pak Darno menutup payung itu dengan satu gerakan pelan, "
    "lalu menggenggam tangan perempuan itu. \"Ayo pulang, Nak. Hujan sudah selesai.\""
)


def main() -> int:
    story = STORY
    # Gate validation, sama seperti yang dipakai scorer: 1-1000 karakter,
    # UTF-8, bukan whitespace saja.
    if not (1 <= len(story) <= 1000):
        print(f"error: story length {len(story)} chars, must be 1-1000", file=sys.stderr)
        return 1
    if not story.strip():
        print("error: story is only whitespace", file=sys.stderr)
        return 1
    story.encode("utf-8")  # raises if not valid UTF-8-encodable

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(story)
    # Self-check: read the file back and verify it is byte-for-byte
    # identical to the story embedded in this program.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != story.encode("utf-8"):
        print("error: written file differs from story", file=sys.stderr)
        return 1
    print(f"wrote {len(story)} chars to {out_path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

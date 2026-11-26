#!/usr/bin/env python3
"""Printer Apology, revisi v2 (Akun 2, @wantorieta15).

Satu baris permintaan maaf dari printer kantor, ditulis ke
$MAKEFUN_OUTPUT_DIR/entry.txt (bawaan /output/entry.txt).
Stdlib saja. Tanpa jaringan, tanpa kredensial, tanpa membaca file lain.

Revisi atas teks builder: adegan dan punchline dipertahankan
(jam di halaman 47 + hubungan dengan stapler), tapi dipangkas
dari 103 menjadi 97 karakter -- "I just" yang mengisi dihapus,
subjeknya dijadikan pasangan ("The stapler and I") supaya
punchline di kata-kata terakhir mendarat lebih langsung.
Cek silang: teks ini berbeda dari entri Akun 1 ("ate your report").
"""

import os

ENTRY = (
    "Sorry I jammed on page 47. "
    "The stapler and I needed a minute alone \u2014 "
    "we're in a relationship now."
)


def build_entry():
    """Kembalikan teks entri: satu baris, 97 karakter, di bawah batas 120."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError("panjang entri %d di luar 1..120" % len(text))
    if "\n" in text or text != text.strip():
        raise ValueError("entri harus satu baris tanpa spasi berlebih")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Tulis langsung (tanpa tempfile + os.replace): grader membaca
    # entry.txt sebagai uid lain, jadi file harus tetap world-readable.
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

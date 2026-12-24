"""Entry final wifi-speed: satu kata + note pendek."""
import os

ENTRY = "Geologic: the toddler graduated during one buffering wheel."


def validate(text):
    # Cek bentuk: satu baris utuh, kata pembuka tunggal, note ringkas.
    if not text or text != text.strip():
        raise ValueError("teks kosong atau ada spasi di tepi")
    if "\n" in text or "\r" in text:
        raise ValueError("entry wajib tepat satu baris")
    if len(text) > 180:
        raise ValueError("total melebihi 180 karakter")
    head, sep, tail = text.partition(":")
    if not sep or not head.strip() or " " in head.strip():
        raise ValueError("kata pembuka harus satu kata sebelum pemisah")
    note = tail.strip()
    if not note:
        raise ValueError("note kosong")
    if len(note) > 100:
        raise ValueError("note melebihi 100 karakter")
    if len(note.split()) > 8:
        raise ValueError("note melebihi 8 kata")
    return note


def write_entry(text):
    """Tulis ke /output bila bisa, kalau tidak ke folder kerja."""
    for target in ("/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")):
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(text)
            return target
        except OSError:
            continue
    raise OSError("tidak ada lokasi tulis yang bisa dipakai")


def main():
    note = validate(ENTRY)
    target = write_entry(ENTRY)
    # Baca balik sebagai bukti isi file tidak berubah di jalan.
    with open(target, encoding="utf-8") as fh:
        assert fh.read() == ENTRY, "isi file berbeda dari entry"
    print(ENTRY)
    print(f"len={len(ENTRY)} note_words={len(note.split())} note_len={len(note)} -> {target}")


if __name__ == "__main__":
    main()

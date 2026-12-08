# CHECK — verifikasi lokal (8 Des 2026, sebelum lapor ke koordinator)

## Entry

- Line (105 karakter + trailing newline = 106 byte, dalam gate 1–280):
  `My calendar is so full I had to book a meeting with myself just to eat lunch, and I still showed up late.`
- `main.py`: stdlib-only, menulis ke `$MAKEFUN_OUTPUT_DIR/entry.txt`
  dulu, lalu `/output/entry.txt`, lalu `entry.txt` di folder script —
  masing-masing dalam try/except OSError. Tidak pernah menulis dulu ke
  folder repo, tidak menghapus/rename/chmod `/output`.

## Freshness

- `.makefun/freshness.json`: `wc -c` = **287** (tepat, + satu trailing LF).
- Round 34630809 (drand quicknet) terbit 2026-12-08 02:09:51 UTC
  (dihitung dari genesis_time 1692803367 + (34630809-1)*3 dtk, dan
  signature cocok dengan api.drand.sh) — SETELAH kompetisi dibuka
  2026-12-08T01:19:47Z. ✓

## Tes lokal gaya grader (8 Des 2026 ~09:17 WIB)

Salinan entry di folder sementara `/tmp/tmp.vxXae4RW5l/ro`, `chmod -R a-w`
(read-only), dijalankan sebagai `nobody` dari cwd `/` dengan
`MAKEFUN_OUTPUT_DIR` menunjuk folder output sementara:

- Run 1 sebagai nobody: **exit 0**
- Run 2 sebagai nobody (output sama): **exit 0**
- sha256 kedua run: identik — **byte-identical: ya**
- Run normal (user biasa, output terpisah): **exit 0**, isi sama persis
  dengan run nobody — **NORMAL MATCHES: ya**
- Isi `entry.txt`: line di atas + `\n` (106 byte), UTF-8, bukan hanya
  whitespace.

Catatan: dua upaya pertama gagal dengan `Permission denied` sebelum tes
berjalan — penyebabnya permission salinan temp (mode 700 pada dir temp
dan 440 pada main.py hasil copy), bukan kode entry. Setelah
`chmod 755` pada dir temp dan `chmod -R a+rX` pada salinan read-only,
kedua run nobody berhasil. Entry asli tidak diubah permission-nya.

## Git

- Beacon-root commit (hanya `.makefun/freshness.json`): `cc7309e`
- Commit kerja di atasnya: lihat HEAD akhir di laporan koordinator.

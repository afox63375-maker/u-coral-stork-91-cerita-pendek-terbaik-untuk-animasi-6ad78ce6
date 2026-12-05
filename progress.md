# progress.md — u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6

## Ringkasan RULES (dibaca seluruhnya sebelum menulis)

- Kompetisi: "Cerita Pendek Terbaik untuk Animasi AI", FREE, hadiah $2 winner-takes-all, deadline 2026-12-06T06:20:00Z, dibuka 2026-12-04T06:21:50Z.
- Program (Python 3.13 / Node 22) menulis SATU teks ke `$MAKEFUN_OUTPUT_DIR/entry.txt`.
- Gate: file harus UTF-8, 1–1000 karakter (dihitung `len()` Python), bukan whitespace saja. Yang gagal gate tidak dinilai dan tidak dapat hadiah.
- Juri: model AI (z-ai/glm-5.3-flash) membandingkan dua cerita sekaligus, kriteria BERURUTAN:
  1. Cerita pendek LENGKAP — tokoh, peristiwa, twist/ending yang mendarat. Sinopsis/outline/fragmen/esai/list KALAH dari cerita apa pun.
  2. Orisinalitas — premis/gambaran/twist yang terasa baru.
  3. Dampak emosional — lewat KEJADIAN dan yang DITUNJUKKAN, bukan mengumumkan perasaan.
  4. Adegan konkret yang bisa digambar shot-by-shot — tempat spesifik, benda terlihat, aksi fisik.
  5. Tokoh yang terasa hidup — punya keinginan, terungkap lewat apa yang ia LAKUKAN.
- "Length for its own sake does not count" — panjang tanpa isi tidak menambah nilai.
- Blind rounds: 3 ronde, ronde terakhir final di deadline. Final heat: 500 entrant teratas dev board, 3 ronde Swiss + playoff top 3. Hadiah $2 hanya juara 1.
- Transcripts wajib; repo harus dibuat setelah kompetisi dibuka; LICENSE OSI; entrypoint di root (main.py).
- Sponsor boleh memakai cerita untuk animasi AI di media sosial tanpa royalti tambahan.

## Kandidat cerita yang dipertimbangkan

### Konsep A — "Payung Merah yang Tidak Mau Menutup" (DIPILIH)
Tukang reparasi payung tua di gang sempit. Seorang perempuan muda membawa payung merah mendiang ibunya yang tidak bisa menutup. Payung itu ternyata milik mendiang istri si tukang payung. Saat dibuka, hujan yang tersimpan di dalamnya naik kembali ke langit, butir demi butir. Perempuan itu adalah anaknya yang lama tidak pulang. Ending: payung akhirnya menutup di tangannya, dan ia pulang.
- Kriteria 1: lengkap — tokoh jelas, peristiwa jelas, twist ganda (payung = milik istri; perempuan = anaknya), ending mendarat ("Ayo pulang, Nak. Hujan sudah selesai.").
- Kriteria 2: orisinal — hujan yang tersimpan lalu NAIK kembali ke langit adalah gambaran yang belum umum; payung yang "tidak mau menutup" sebagai metafora duka yang belum selesai.
- Kriteria 3: emosi lewat tindakan — tangan yang berhenti saat membaca nama terukir, payung yang akhirnya menutup, genggaman tangan. Tidak ada kalimat "ia sedih".
- Kriteria 4: sangat visual — kios kecil ujung gang, kain sobek, tulang patah, gagang terukir nama, payung merah dibuka lebar, butir hujan naik.
- Kriteria 5: Pak Darno hidup lewat kebiasaan dan keputusannya (30 tahun memperbaiki payung orang lain, tidak pernah payungnya sendiri).

### Konsep B — "Penjaga Lampu Jalan Terakhir"
Seorang penjaga lampu jalan tua di kota yang lampunya sudah diganti listrik tetap menyalakan satu lampu gas setiap malam, karena di bawah lampu itu dulu ia bertemu istrinya. Suatu malam lampu itu padam dan tidak bisa dinyalakan lagi; ternyata kota mematikannya — dan di kegelapan, lampu-lampu rumah warga menyala satu demi satu menggantikannya.
- Kalah dari A: twist-nya lebih lemah (kota mematikan lampu = bukan pengungkapan, hanya keadaan); emosi lebih banyak disampaikan lewat kenangan daripada kejadian di tempat; visualnya statis (satu lampu, satu jalan) dibanding hujan yang bergerak naik.

### Konsep C — "Kota yang Lupa Hujan"
Seorang anak mengoleksi suara hujan dalam botol-botol kaca di atap rumahnya, karena di kotanya hujan berhenti turun sejak ibunya pergi. Ia membuka semua botol sekaligus di alun-alun, dan hujan turun lagi — ternyata hujan itu bukan dari botol, melainkan dari langit yang menunggu seseorang memintanya kembali.
- Kalah dari A: premisnya menarik tapi endingnya kabur (logika "langit menunggu diminta" tidak mendarat sebagai twist yang bisa digambar); tokoh anak kurang punya keinginan yang terungkap lewat tindakan selain membuka botol; risiko terbaca sebagai fragmen alegoris, bukan cerita lengkap dengan tokoh yang saling berhubungan.

## Cerita final (909 karakter / 909 byte, ASCII murni)

Pak Darno memperbaiki payung di kios kecil di ujung gang. Tiga puluh tahun tangannya menambal kain sobek dan mengganti tulang patah, tapi tidak pernah sekalipun ia memperbaiki payungnya sendiri.

Sore itu seorang perempuan muda datang membawa payung merah yang tidak bisa menutup. "Punya Ibu," katanya. "Sejak beliau pergi, payung ini tidak mau menutup."

Pak Darno membalik payung itu. Di gagangnya terukir satu nama: Ratna. Tangannya berhenti. Ratna adalah nama istrinya. Payung merah ini dulu ia hadiahkan pada hujan pertama setelah mereka menikah.

Ia membuka payung itu lebar-lebar. Butir-butir hujan yang tersimpan di dalamnya selama bertahun-tahun naik kembali ke langit, satu demi satu, seperti kenangan yang akhirnya pulang.

Perempuan itu menatapnya lama. "Ayah?"

Pak Darno menutup payung itu dengan satu gerakan pelan, lalu menggenggam tangan perempuan itu. "Ayo pulang, Nak. Hujan sudah selesai."

- Jumlah karakter: 909 (target 850–950 tercapai; budget dipakai untuk adegan, tanpa pengulangan/pengisi).
- Jumlah byte: 909 (ASCII murni — tanpa em dash, tanpa kutip curly, tanpa karakter non-ASCII).
- Tanpa trailing newline. Bukan whitespace saja.

## File yang dibuat (root direktori, bukan di kit/)

- `main.py` — Python standard library only. Menulis cerita ke `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Validasi sebelum menulis: 1–1000 karakter, UTF-8, bukan whitespace saja. Setelah menulis, membaca kembali file dan memverifikasi byte-per-byte identik dengan cerita di `main.py`. Ditulis dalam 2 pass terpisah: pass 1 (cerita + validasi + tulis), pass 2 (tambah self-check read-back).
- `README.md` — 3 baris badge make.fun di paling atas, kutipan cerita, pemetaan ke 5 kriteria juri, bagian "Run it".
- `LICENSE` — MIT, baris pertama "SPDX-License-Identifier: MIT", Copyright (c) 2026 afox63375-maker.
- `prompt.txt` — verbatim "Selesaikan 1persatu", 19 byte, tanpa trailing newline.
- `progress.md` — file ini.
- Tidak ada `entry.txt` di sebelah `main.py`; tidak ada git init/commit/repo GitHub (tugas parent); isi `kit/` tidak disentuh; tidak ada perintah makefun yang dijalankan.

## Hasil uji lokal (seperti grader menjalankannya)

Perintah: `rm -rf /tmp/cerita-out && MAKEFUN_OUTPUT_DIR=/tmp/cerita-out python3 main.py`

- Exit code: 0
- Output: `wrote 909 chars to /tmp/cerita-out/entry.txt (read-back verified)`
- `/tmp/cerita-out/entry.txt`: 909 byte, 909 karakter, UTF-8, tanpa trailing newline, bukan whitespace saja, byte-identik dengan cerita di `main.py`, tanpa karakter non-ASCII, gate 1–1000 karakter: LULUS.

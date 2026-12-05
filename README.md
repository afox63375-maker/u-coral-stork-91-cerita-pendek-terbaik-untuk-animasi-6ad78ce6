[![make.fun · u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/afox63375-maker/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/afox63375-maker/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

# Payung Merah yang Tidak Mau Menutup

Entri untuk [Cerita Pendek Terbaik untuk Animasi AI](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6) — satu cerita pendek orisinal berbahasa Indonesia, 909 karakter, yang ditulis `main.py` (Python standard library only) ke `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Cerita

> Pak Darno memperbaiki payung di kios kecil di ujung gang. Tiga puluh tahun tangannya menambal kain sobek dan mengganti tulang patah, tapi tidak pernah sekalipun ia memperbaiki payungnya sendiri.
>
> Sore itu seorang perempuan muda datang membawa payung merah yang tidak bisa menutup. "Punya Ibu," katanya. "Sejak beliau pergi, payung ini tidak mau menutup."
>
> Pak Darno membalik payung itu. Di gagangnya terukir satu nama: Ratna. Tangannya berhenti. Ratna adalah nama istrinya. Payung merah ini dulu ia hadiahkan pada hujan pertama setelah mereka menikah.
>
> Ia membuka payung itu lebar-lebar. Butir-butir hujan yang tersimpan di dalamnya selama bertahun-tahun naik kembali ke langit, satu demi satu, seperti kenangan yang akhirnya pulang.
>
> Perempuan itu menatapnya lama. "Ayah?"
>
> Pak Darno menutup payung itu dengan satu gerakan pelan, lalu menggenggam tangan perempuan itu. "Ayo pulang, Nak. Hujan sudah selesai."

## Pemetaan ke 5 kriteria juri

1. **Cerita lengkap** — tokoh (Pak Darno, perempuan muda), peristiwa (payung dibawa untuk diperbaiki), twist ganda (payung itu milik istrinya; perempuan itu anaknya), ending yang mendarat (payung menutup, ayah dan anak pulang bersama).
2. **Orisinalitas** — hujan yang tersimpan di dalam payung lalu naik kembali ke langit, butir demi butir; payung yang "tidak mau menutup" sebagai penanda duka yang belum selesai.
3. **Dampak emosional** — rindu dan kehilangan ditunjukkan lewat tindakan: tangan yang berhenti saat membaca nama terukir, payung yang akhirnya menutup, genggaman tangan. Tidak ada kalimat yang mengumumkan perasaan.
4. **Adegan konkret, shot-by-shot** — kios kecil di ujung gang, kain sobek, tulang payung patah, gagang terukir nama, payung merah dibuka lebar, butir hujan naik ke langit.
5. **Tokoh yang hidup** — Pak Darno punya keinginan yang terungkap lewat apa yang ia lakukan: tiga puluh tahun memperbaiki payung orang lain tapi tidak pernah payungnya sendiri, lalu akhirnya menutup payung itu dan pulang.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cerita-out python3 main.py
cat /tmp/cerita-out/entry.txt
```

Program memvalidasi cerita sebelum menulis (1–1000 karakter, UTF-8, bukan whitespace saja), lalu membaca kembali file hasil tulis dan memverifikasi byte-per-byte identik dengan cerita di `main.py`. Tidak ada trailing newline di `entry.txt`.

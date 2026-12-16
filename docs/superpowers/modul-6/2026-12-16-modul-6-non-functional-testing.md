# PKPL Modul 6 — Non-Functional Testing (Record)

Wiji Fiko Teren — NIM 202310370311437 (ganjil) — Informatika AD / PKPL D, Universitas Muhammadiyah Malang.
Dikerjakan 16 Desember 2026. SUT: AppCenter (Ziqva Labs), scope Member.

Catatan penyimpanan: record superpowers ini hanya berisi file TEKS (UTF-8), sama seperti Modul 4/5.
Binary (docx/pdf/zip/png) tidak ikut terpush; file finalnya ada di Mac
`/Users/fiko942/Desktop/Prak. PKPL/Modul 6/`. Kredensial demo lokal tidak ditulis di repo ini;
akun demo ada di catatan demo lokal di Mac fiko.

## Ketentuan modul

- Modul 6 = Non-Functional Testing, praktiknya dibatasi performance testing.
- Pre-lab (proyek web, NIM ganjil): performance testing memakai Pingdom pada website I-Lab
  (https://i-lab.umm.ac.id/) dan Informatika UMM (https://informatika.umm.ac.id/),
  dianalisis mendalam, dibandingkan, lalu dipresentasikan ke asisten.
- Lab Session: performance testing proyek sendiri; tool ditentukan status hosting —
  Pingdom bila hosted, Lighthouse bila masih lokal. NIM ganjil hanya menentukan website pre-lab,
  bukan tool Lab Session. Dokumentasi memakai template resmi Non-Functional Web Testing Template,
  termasuk screenshot, penjelasan, dan link dokumentasi proyek
  (https://github.com/fiko942/appcenter-pkpl).
- Rubrik: Analysis of Testing Results 40%, Understanding and Fluency in Demo Presentation 35%,
  Completeness of Documentation 25%.
- PDF modul tidak menyebutkan deadline H-1 / kewajiban upload ILAB (berbeda dengan Modul 5).

## Hasil pre-lab (Pingdom, lokasi Asia - Japan - Tokyo, 16 Des 2026 malam)

Lokasi uji sama untuk kedua website agar perbandingan adil.

### I-Lab — https://i-lab.umm.ac.id/

- Dua run konsisten: load 1,46 dtk lalu 1,36 dtk; grade/ukuran/request identik.
- Grade B 86, page size 2,6 MB, 35 request, semua 200 OK, satu domain.
- Bottleneck: gambar 2,1 MB (78,55% ukuran halaman).
- Rekomendasi Pingdom terlemah: Add Expires headers F 45, Make fewer HTTP requests E 60;
  gzip A 100.
- Report: https://tools.pingdom.com/#689fd23dc0800000 (pembanding run 1: #689fd11919400000).

### Informatika UMM — https://informatika.umm.ac.id/

- Grade D 68, load 3,31 dtk, page size 4,1 MB, 158 request.
- Bottleneck: request JS/CSS plugin WordPress (59 script + 53 CSS), JS 1,8 MB (43,46%),
  font 887,8 KB, embed YouTube 976,9 KB (24,73%) dari domain pihak ketiga.
- Rekomendasi Pingdom terlemah: gzip F, Expires headers F, fewer HTTP requests F.
- Report: https://tools.pingdom.com/#689fd1c250800000.

### Perbandingan

Informatika hanya sekitar 58% lebih besar (4,1 vs 2,6 MB) tetapi sekitar 2,4x lebih lambat
(3,31 vs 1,36 dtk). Penyebabnya jumlah request 4,5x lipat (158 vs 35), gzip yang belum
memadai, dan domain pihak ketiga — bukan ukuran halaman saja. Catatan jujur: fungsi kedua
website berbeda (aplikasi layanan vs portal konten) dan hasil Pingdom adalah potret sesaat
dari Tokyo; yang dibandingkan adalah pola bottleneck-nya.

Deliverable pre-lab: `Pre-Lab_Modul-6_Pingdom_I-Lab-Informatika.docx` (+ PDF), dibangun dari
template resmi, 5 screenshot bukti, placeholder/sisa contoh template terverifikasi tidak ada.

## Perjalanan Lab Session

1. Awalnya Lab Session dikerjakan via Pingdom ke production https://appcenter.ziqva.com/
   (hosted = Pingdom): dua run konsisten, grade B 87, load 955 ms (run 1: 1,17 dtk),
   3,1 MB, 9 request; bottleneck bundle JS SPA 3,0 MB (97,62%) tanpa gzip.
   Dokumennya `Lab-Session_Modul-6_Pingdom_AppCenter.docx` tetap disimpan di folder Modul 6
   tetapi bukan lagi dokumen utama.
2. Fiko kemudian beralih ke versi lokal, sehingga tool-nya menjadi Lighthouse
   (lokal = Lighthouse) dan dokumen Lab Session dibuat ulang versi lokal.

## Setup lokal

- Database online proyek sedang down/tidak bisa diakses, jadi dipakai MySQL lokal DBngin
  (MySQL 8.4.7, port 3306, root tanpa password) di Mac fiko.
- Database lokal `appcenter_pkpl` dibuat; skema Prisma copy PKPL berisi 40 model dan
  diterapkan sebagai 40 tabel. Metode jujur: DDL MySQL digenerate dari `prisma/schema.prisma`
  lalu dieksekusi di DBeaver — bukan perintah `prisma db push` (engine Prisma gagal diunduh
  di VM). File SQL-nya ikut di folder ini sebagai `setup-database-lokal.sql`
  (kredensial demo di dalamnya disamarkan).
- Seed demo: 1 Member, 1 admin, 1 kategori, 3 produk katalog. Data production TIDAK dimigrasi
  karena database online down dan tidak bisa diekspor; yang dimigrasi adalah skema + seed demo.
- AppCenter dijalankan lokal di http://localhost:4829 dengan DATABASE_URL lokal lewat
  environment variable shell; `.env` production tidak dibaca dan tidak diubah
  (terverifikasi ukuran/mtime sama sebelum-sesudah).
- Login Member demo dan dashboard Member terverifikasi terbuka normal.

## Hasil Lighthouse (Chrome DevTools, Desktop, kategori Performance, 3 run per halaman)

Lighthouse 13.6.0, Navigation mode, tab Lighthouse bawaan DevTools (tanpa extension).

### Halaman login (/#/member/login)

- Skor run: 100 / 99 / 100 — median 100.
- Median FCP 594 ms, LCP 594 ms, TBT 0 ms, CLS 0, Speed Index 687 ms.
- Byte weight 2,94 MB, 16 request.

### Dashboard Member (/#/member/dashboard, setelah login)

- Skor run: 71 / 98 / 99 — median 98.
- Median FCP 565 ms, LCP 565 ms, TBT 0 ms, CLS 0,004, Speed Index 1.543 ms.
- Byte weight 2,79 MB, 12 request.
- Run 1 jauh lebih lambat (71, FCP/LCP 2,6 dtk) = cold start (cache dingin + kompilasi awal
  Tailwind CDN); run 2–3 stabil 98–99. Semua run dilaporkan apa adanya, median yang dipakai.

### Bottleneck dan rekomendasi

- Bundle JavaScript SPA ±2,72 MB (92–97% byte weight); opportunity terbesar Lighthouse:
  Reduce unused JavaScript ±2,4 MB. Unused CSS 38–53 KiB, minify JS 17 KiB, minify CSS 16 KiB.
- Request sedikit (12–16) dan respons server lokal 0–20 ms, jadi bottleneck bukan
  server/database, melainkan ukuran bundle di browser.
- Rekomendasi: code splitting/lazy loading per route, build Tailwind lokal (bukan CDN runtime),
  minify JS/CSS, gzip/brotli + header cache di production.

JSON bukti 6 run Lighthouse ada di subfolder `lighthouse/` pada record ini.

## Deliverables dan lokasi

Di Mac `/Users/fiko942/Desktop/Prak. PKPL/Modul 6/`:

- `Pre-Lab/` — siap upload, persis 2 file: laporan pre-lab docx + pdf.
  ZIP siap upload `Pre-Lab_Modul-6_Wiji-Fiko-Teren_202310370311437.zip` ada di folder Modul 6
  (isi terverifikasi 2 file, testzip bersih). Dokumen pre-lab diaudit penuh: tidak ada
  placeholder, sisa contoh template, jejak AI, atau catatan internal; identitas dan angka
  konsisten.
- `Demo/` — perlengkapan presentasi, 6 file: `Agenda_Demo_Modul_6.txt`,
  `Cheat_Sheet_Demo_Modul_6.txt`, `Catatan_Demo_Modul_6.txt`,
  `Catatan_Demo_LabSession_Lokal_Modul_6.txt`,
  `Lab-Session_Modul-6_Lighthouse-Lokal_AppCenter.docx`,
  `Pre-Lab_Modul-6_Pingdom_I-Lab-Informatika.docx`.
- Dokumen Lab Session lokal: `Lab-Session_Modul-6_Lighthouse-Lokal_AppCenter.docx`
  (10 halaman, 7 gambar bukti, dari template resmi, placeholder terverifikasi tidak ada).
- Catatan plan, template resmi, dokumen Pingdom production lama, dan `setup-database-lokal.sql`
  juga tetap ada di folder Modul 6.

Di repo ini (`docs/superpowers/modul-6/`): record ini, 3 catatan plan, 2 catatan demo,
agenda + cheat sheet demo (kredensial demo disamarkan), `setup-database-lokal.sql`
(kredensial demo disamarkan), 6 JSON Lighthouse, dan 3 builder script
(`build_report.py`, `build_labsession.py`, `build_labsession_local.py`).

## Status tersisa

- Fiko mengupload ZIP pre-lab ke LMS/iLab.
- Fiko mempresentasikan analisis pre-lab dan demo Lab Session ke asisten.
- Server AppCenter lokal ditinggalkan berjalan di terminal editor Mac fiko untuk demo
  (stop dengan Ctrl+C); database lokal `appcenter_pkpl` ada di DBngin.

## Batasan (jujur)

- Skor Lighthouse lokal cenderung lebih tinggi karena tanpa latensi internet
  (server dan browser satu mesin; Desktop preset tetap simulasi throttling RTT 40 ms,
  throughput 10.240 Kbps, CPU multiplier 1). Di production skor akan lebih rendah.
- Data yang diuji adalah seed demo, bukan data production.
- Hanya kategori Performance, mode Desktop, dua halaman Member (login + dashboard).
- Skema diterapkan via DDL hasil generate dari schema.prisma, bukan `prisma db push`.

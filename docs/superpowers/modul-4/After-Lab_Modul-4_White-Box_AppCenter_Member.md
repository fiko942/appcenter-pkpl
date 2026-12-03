# After-Lab Modul 4 — White-Box Testing AppCenter Member

Nama: Wiji Fiko Teren
NIM: 202310370311437
Mata Kuliah: Pengujian dan Penjaminan Kualitas Perangkat Lunak (PKPL)
SUT: AppCenter of Ziqva Labs v2.0.0-pkpl (Member)
Branch: https://github.com/fiko942/appcenter-pkpl/tree/testing
GitHub Issue: https://github.com/fiko942/appcenter-pkpl/issues/2

## Latar belakang perbaikan

Demo susulan Modul 4 memberi catatan bahwa branch pengujian harus dibedakan, satu test case dibuat dalam satu commit pada branch khusus testing, dan metode pengujian yang dipakai cukup dua untuk delapan fitur yang diajukan sejak Modul 1. Pemeriksaan terhadap PDF Modul 4 menunjukkan branch `testing` dan dua metode Statement Testing serta Branch Testing sejalan dengan modul. Pola satu test case satu commit diperlakukan sebagai koreksi demo yang lebih ketat daripada teks PDF, sehingga perbaikan ini mengikutinya untuk kebutuhan demo.

Basis delapan fitur memakai Test Plan Modul 1 rev. 1.1: Login Member, Register Member, Forgot Password, Order & Checkout Produk, Manajemen Lisensi & Rebind HWID, Software Download Center, Portal Afiliasi & Payout, dan Manajemen Profil Pengguna. Tutorial Hub pada Modul 2 dicatat sebagai substitusi fitur kedelapan dan tidak dipakai sebagai basis Modul 4.

## Metode

Pengujian memakai Statement Testing dan Branch Testing pada unit terpilih dari `MemberController`. Test doubles yang digunakan meliputi Mock/Stub Prisma delegate, Stub security rate limiter, Stub email service, Stub konfigurasi GoQRIS, serta Stub download/SFTP service. Setiap test case disimpan sebagai file terpisah di `scripts/modul4/cases/` dan dipush sebagai satu commit pada branch `testing`.

## Hasil

Total 32 test case dijalankan dan seluruhnya PASS pada eksekusi unit test lokal. Coverage matrix rinci tersedia pada `coverage-matrix-modul-4.md`. Laporan DOCX final berbasis template white-box memuat screenshot kode, screenshot terminal hasil pengujian, rincian coverage per fitur, test doubles, dan commit per test case. Bukti eksekusi per test case tersedia pada folder `Bukti/` dalam paket ZIP.

## Catatan verifikasi

Eksekusi pada VM Muse memakai `ts-node --transpile-only` karena generated Prisma client pada repo bersifat gitignored dan `prisma generate` gagal jaringan saat verifikasi VM. Test mengganti delegate Prisma yang dieksekusi, sehingga logika controller yang diuji tetap kode SUT. Pada Mac dengan generated Prisma client yang sudah tersedia, test yang sama dapat dijalankan tanpa stub generated client VM.

## Kesimpulan

Perbaikan Modul 4 memenuhi catatan demo: branch khusus `testing`, dua metode white-box, delapan fitur basis Modul 1, satu test case satu commit, coverage matrix, evidence per test case, dan laporan after-lab terpisah dari pre-lab.

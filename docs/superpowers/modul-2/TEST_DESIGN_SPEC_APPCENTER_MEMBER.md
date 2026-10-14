# TEST DESIGN SPECIFICATION (TDS) & TEST TRACEABILITY MATRIX (TTM)
## APPCENTER OF ZIQVA LABS — ROLE: MEMBER
### Praktikum Penjaminan Kualitas Perangkat Lunak (PKPL) — Modul 2

---

### Informasi Dokumen
| Bidang | Detail |
| :--- | :--- |
| **Identifikasi Dokumen** | `TDS-TTM-APPCENTER-MOD2-202310370311437` |
| **Aplikasi / Sistem** | AppCenter of Ziqva Labs (v2.0.0-pkpl) |
| **Dasar Pengujian (*Test Basis*)** | Modul 1 Test Plan (`TP-APPCENTER-MOD1-202310370311437`) |
| **Peran yang Diuji** | Member (Pengguna Terdaftar / Pembeli Lisensi Software) |
| **Nama Praktikan** | Wiji Fiko Teren |
| **NIM** | 202310370311437 |
| **Kelas** | Informatika AD / Penjaminan Kualitas Perangkat Lunak D |
| **Institusi** | Program Studi Informatika, Universitas Muhammadiyah Malang |
| **Tanggal Pembuatan** | 14 Oktober 2026 |
| **Status Dokumen** | Final / Siap Demonstrasi |

---

## 1. Requirements

Berdasarkan *Test Basis* Rencana Pengujian Modul 1, terdapat 8 kebutuhan fungsional (*Software Requirements*) peran Member yang menjadi landasan spesifikasi pengujian:

- **RQ-MEM-001**: Sistem harus mengizinkan Member untuk melakukan autentikasi login menggunakan kredensial email dan kata sandi yang valid, menolak kredensial tidak valid dengan pesan kesalahan informatif, serta memblokir upaya login berulang yang melebihi batas percobaan (*rate limiting* maksimal 5 kali kegagalan per alamat IP) untuk mencegah serangan *brute force*.
- **RQ-MEM-002**: Sistem harus menyediakan fasilitas pendaftaran (*registration*) akun Member baru dengan memvalidasi keunikan alamat email, memverifikasi sintaks format email standar, memastikan panjang kata sandi minimal 6 karakter, mengonfirmasi kesesuaian pengulangan kata sandi, serta menolak pendaftaran dengan parameter tidak valid.
- **RQ-MEM-003**: Sistem harus menyediakan fasilitas permohonan pemulihan kata sandi (*forgot password*) bagi Member yang lupa kata sandi dengan mengirimkan tautan atau token reset yang valid ke alamat email terdaftar, serta menolak permintaan pemulihan untuk alamat email yang tidak terdaftar dalam basis data.
- **RQ-MEM-004**: Sistem harus mengizinkan Member untuk melakukan penelusuran katalog produk digital, memilih lisensi aplikasi, menerapkan kupon/voucher diskon yang valid dengan kalkulasi pemotongan harga yang akurat, serta membuat tagihan pemesanan (*checkout invoice*) melalui kanal pembayaran GoQRIS atau Xendit secara deterministik.
- **RQ-MEM-005**: Sistem harus mengizinkan Member untuk memonitor status lisensi aktif produk yang dimiliki, melakukan pengikatan identitas mesin perangkat (*Hardware ID / Machine ID binding*) sesuai kuota lisensi, serta mengeksekusi pelepasan lisensi (*unbind/rebind*) saat pengguna bermigrasi ke perangkat komputasi baru.
- **RQ-MEM-006**: Sistem harus menyediakan repositori *Software Download Center* yang memungkinkan Member mengunduh berkas installer binary aplikasi resmi dengan validasi kepemilikan lisensi aktif dan token unduhan temporer yang aman (*secure temporary download token*), serta memblokir akses unduhan tanpa lisensi valid.
- **RQ-MEM-007**: Sistem harus menyediakan portal kemitraan afiliasi bagi Member untuk memantau metrik performa referral, akumulasi saldo komisi penjualan, mencatatkan nomor rekening bank atau dompet digital (*e-wallet*), serta mengajukan pencairan dana (*payout request*) dengan validasi kecukupan batas minimum penarikan saldo.
- **RQ-MEM-008**: Sistem harus menyediakan pusat panduan penggunaan (*Tutorial Hub*) yang mengizinkan Member untuk menelusuri katalog panduan teknis, memfilter materi dokumentasi berdasarkan kategori software, serta memutar konten video panduan pada antarmuka *modal video player* yang responsif.

---

## 2. Feature Sets

Setiap *Software Requirement* ditransformasikan menjadi *Feature Set* terstruktur yang mendefinisikan sasaran fungsionalitas (*Objective*), tingkat prioritas (*Priority*), dan penelusuran balik (*Traceability*):

### FS-MEM-001 – Member Authentication & Access Security
- **Objective**: Mengelola proses autentikasi sesi Member, verifikasi kredensial email dan password, serta penegakan sistem keamanan *rate limiting* berbasis IP untuk menangkal upaya intrusi *brute-force*.
- **Priority**: High
- **Traceability**: RQ-MEM-001

### FS-MEM-002 – Member Account Registration & Validation
- **Objective**: Mengelola alur pendaftaran akun pengguna baru, verifikasi keunikan dan format email, penegakan kebijakan keamanan kata sandi minimal 6 karakter, serta inisialisasi profil pengguna.
- **Priority**: High
- **Traceability**: RQ-MEM-002

### FS-MEM-003 – Password Recovery & Reset Token Dispatch
- **Objective**: Mengelola alur pemulihan kredensial akun Member melalui validasi keberadaan email terdaftar dan pengiriman token/tautan reset yang aman menuju kotak masuk email pengguna.
- **Priority**: Medium
- **Traceability**: RQ-MEM-003

### FS-MEM-004 – Digital Product Order & Payment Checkout
- **Objective**: Memfasilitasi eksplorasi katalog produk lisensi digital, validasi kode kupon diskon dan kalkulasi nominal subtotal/diskon/total, serta penerbitan transaksi faktur pembayaran via GoQRIS dan Xendit.
- **Priority**: High
- **Traceability**: RQ-MEM-004

### FS-MEM-005 – License Lifecycle & HWID Machine Binding
- **Objective**: Mengelola siklus hidup lisensi software pengguna, pengikatan identitas perangkat keras (*Machine ID/HWID*), verifikasi kuota perangkat terikat, serta proses pelepasan (*unbind*) dan pengikatan ulang (*rebind*).
- **Priority**: High
- **Traceability**: RQ-MEM-005

### FS-MEM-006 – Secure Software Binary Download Center
- **Objective**: Mengamankan repositori distribusi berkas instalasi aplikasi digital dengan memvalidasi kepemilikan lisensi aktif serta menghasilkan token unduhan temporer yang terenkripsi dan terlindungi.
- **Priority**: High
- **Traceability**: RQ-MEM-006

### FS-MEM-007 – Affiliate Portal & Commission Payout Processing
- **Objective**: Melacak metrik rujukan mitra (*clicks & conversions*), mengelola akumulasi saldo komisi, memvalidasi nomor rekening pencairan tujuan, dan memproses pengajuan penarikan dana (*payout request*) sesuai ambang batas nominal.
- **Priority**: Medium
- **Traceability**: RQ-MEM-007

### FS-MEM-008 – Tutorial Knowledge Hub & Video Player
- **Objective**: Menyediakan repositori materi panduan operasional software, menyediakan mekanisme penyaringan (*filter*) kategori produk, serta memutar berkas multimedia video panduan melalui *modal player*.
- **Priority**: Low
- **Traceability**: RQ-MEM-008

---

## 3. Test Conditions

Tabel berikut mendefinisikan 24 kondisi pengujian (*Test Conditions*) yang mencakup spektrum skenario masukan valid (*positive test*), skenario batas (*boundary test*), dan skenario tidak valid / penanganan galat (*negative / error handling test*):

| ID | Feature Set | Description | Priority | Traceability |
| :---: | :---: | :--- | :---: | :---: |
| **TCond-MEM-001** | FS-MEM-001 | Autentikasi login Member menggunakan kredensial email dan password yang valid | High | RQ-MEM-001 |
| **TCond-MEM-002** | FS-MEM-001 | Autentikasi login Member menggunakan kombinasi email tidak terdaftar atau password salah | High | RQ-MEM-001 |
| **TCond-MEM-003** | FS-MEM-001 | Pembatasan akses login akibat pelanggaran ambang batas percobaan gagal (Rate Limiting IP) | High | RQ-MEM-001 |
| **TCond-MEM-004** | FS-MEM-002 | Registrasi akun Member baru dengan data lengkap, email unik, dan password valid | High | RQ-MEM-002 |
| **TCond-MEM-005** | FS-MEM-002 | Registrasi akun Member dengan variasi panjang password pada batas minimum 6 karakter | High | RQ-MEM-002 |
| **TCond-MEM-006** | FS-MEM-002 | Registrasi akun Member dengan email yang telah terdaftar sebelumnya (duplikasi email) | High | RQ-MEM-002 |
| **TCond-MEM-007** | FS-MEM-003 | Pengajuan pemulihan kata sandi dengan alamat email Member yang sah dan terdaftar | Medium | RQ-MEM-003 |
| **TCond-MEM-008** | FS-MEM-003 | Pengajuan pemulihan kata sandi dengan alamat email yang tidak terdaftar dalam sistem | Medium | RQ-MEM-003 |
| **TCond-MEM-009** | FS-MEM-003 | Pengajuan pemulihan kata sandi dengan format sintaks email tidak valid atau field kosong | Medium | RQ-MEM-003 |
| **TCond-MEM-010** | FS-MEM-004 | Checkout lisensi produk dengan kupon diskon valid dan pembuatan invoice GoQRIS/Xendit | High | RQ-MEM-004 |
| **TCond-MEM-011** | FS-MEM-004 | Penerapan kode kupon diskon yang telah kedaluwarsa, tidak valid, atau mencapai kuota | High | RQ-MEM-004 |
| **TCond-MEM-012** | FS-MEM-004 | Checkout produk tanpa kupon dan verifikasi kalkulasi total harga normal serta status invoice | High | RQ-MEM-004 |
| **TCond-MEM-013** | FS-MEM-005 | Pengikatan Hardware ID (Machine ID Binding) pertama kali pada lisensi aktif yang valid | High | RQ-MEM-005 |
| **TCond-MEM-014** | FS-MEM-005 | Pelepasan lisensi (Unbind HWID) dan pengikatan ulang (Rebind HWID) ke perangkat baru | High | RQ-MEM-005 |
| **TCond-MEM-015** | FS-MEM-005 | Pengikatan HWID pada lisensi yang telah kedaluwarsa atau melebihi kuota perangkat | High | RQ-MEM-005 |
| **TCond-MEM-016** | FS-MEM-006 | Pengunduhan binary installer aplikasi dengan status lisensi aktif dan token valid | High | RQ-MEM-006 |
| **TCond-MEM-007** | FS-MEM-006 | Penolakan pengunduhan installer aplikasi pada lisensi yang kedaluwarsa atau dibekukan | High | RQ-MEM-006 |
| **TCond-MEM-008** | FS-MEM-006 | Penolakan pengunduhan installer akibat token unduhan kedaluwarsa, tidak sah, atau manipulasi | High | RQ-MEM-006 |
| **TCond-MEM-019** | FS-MEM-007 | Peninjauan statistik performa tautan referral afiliasi dan akumulasi saldo komisi | Medium | RQ-MEM-007 |
| **TCond-MEM-020** | FS-MEM-007 | Pengajuan pencairan dana komisi afiliasi (Payout Request) dengan saldo memenuhi minimum | Medium | RQ-MEM-007 |
| **TCond-MEM-021** | FS-MEM-007 | Pengajuan pencairan dana komisi afiliasi dengan nominal saldo di bawah ambang minimum | Medium | RQ-MEM-007 |
| **TCond-MEM-022** | FS-MEM-008 | Penelusuran katalog tutorial panduan penggunaan software dan filtering kategori produk | Low | RQ-MEM-008 |
| **TCond-MEM-023** | FS-MEM-008 | Pemutaran video tutorial interaktif pada modal dialog pemutar terintegrasi | Low | RQ-MEM-008 |
| **TCond-MEM-024** | FS-MEM-008 | Penanganan kondisi pencarian tutorial dengan kata kunci atau filter kategori nihil | Low | RQ-MEM-008 |

---

## 4. Coverage Items

Tabel berikut menjabarkan 32 elemen cakupan pengujian (*Coverage Items*) yang mendetailkan komponen UI, parameter API, dan logika aturan bisnis yang harus diverifikasi:

| ID | Description | Related Test Condition | Priority | Traceability |
| :---: | :--- | :---: | :---: | :---: |
| **CI-MEM-001** | Validasi input kredensial email dan password pada form login Member | TCond-MEM-001 | High | RQ-MEM-001 |
| **CI-MEM-002** | Verifikasi penerbitan session cookie / JWT token autentikasi login berhasil | TCond-MEM-001 | High | RQ-MEM-001 |
| **CI-MEM-003** | Penanganan pesan kesalahan login untuk kredensial yang salah | TCond-MEM-002 | High | RQ-MEM-001 |
| **CI-MEM-004** | Mekanisme pembatasan request IP (Rate Limiter threshold max 5 attempts) | TCond-MEM-003 | High | RQ-MEM-001 |
| **CI-MEM-005** | Form registrasi Member dan input kelengkapan nama, email, dan password | TCond-MEM-004 | High | RQ-MEM-002 |
| **CI-MEM-006** | Validasi aturan panjang password registrasi (batas minimum 6 karakter) | TCond-MEM-005 | High | RQ-MEM-002 |
| **CI-MEM-007** | Validasi keunikan alamat email pada basis data untuk mencegah duplikasi akun | TCond-MEM-006 | High | RQ-MEM-002 |
| **CI-MEM-008** | Validasi sintaks format alamat email registrasi (RFC 5322 compliance) | TCond-MEM-004 | High | RQ-MEM-002 |
| **CI-MEM-009** | Input field alamat email pada form permohonan reset password | TCond-MEM-007 | Medium | RQ-MEM-003 |
| **CI-MEM-010** | Mekanisme dispatching email notifikasi dan token reset password terenkripsi | TCond-MEM-007 | Medium | RQ-MEM-003 |
| **CI-MEM-011** | Penanganan respon sistem terhadap permohonan reset email yang tidak terdaftar | TCond-MEM-008 | Medium | RQ-MEM-003 |
| **CI-MEM-012** | Validasi penolakan format email tidak valid pada form pemulihan password | TCond-MEM-009 | Medium | RQ-MEM-003 |
| **CI-MEM-013** | Pemilihan produk software dan lisensi pada katalog transaksi checkout | TCond-MEM-010 | High | RQ-MEM-004 |
| **CI-MEM-014** | Validasi kode voucher kupon diskon dan kalkulasi pemotongan nominal harga | TCond-MEM-010 | High | RQ-MEM-004 |
| **CI-MEM-015** | Penanganan pesan kesalahan kode kupon tidak valid, kedaluwarsa, atau kuota habis | TCond-MEM-011 | High | RQ-MEM-004 |
| **CI-MEM-016** | Pembuatan tagihan invoice pembayaran multi-channel (GoQRIS / Xendit Gateway) | TCond-MEM-012 | High | RQ-MEM-004 |
| **CI-MEM-017** | Monitoring daftar lisensi aktif dan atribut masa aktif (expiry date) | TCond-MEM-013 | High | RQ-MEM-005 |
| **CI-MEM-018** | Form input dan validasi format string Machine ID / Hardware ID (HWID) | TCond-MEM-013 | High | RQ-MEM-005 |
| **CI-MEM-019** | Prosedur pelepasan kaitan perangkat (HWID Unbind) dan update status lisensi | TCond-MEM-014 | High | RQ-MEM-005 |
| **CI-MEM-020** | Validasi batasan kuota perangkat maksimal (device seat limit) dan status expired | TCond-MEM-015 | High | RQ-MEM-005 |
| **CI-MEM-021** | Tampilan repositori berkas binary installer aplikasi pada Download Center | TCond-MEM-016 | High | RQ-MEM-006 |
| **CI-MEM-022** | Verifikasi status lisensi aktif sebagai prasyarat otorisasi hak unduh installer | TCond-MEM-016 | High | RQ-MEM-006 |
| **CI-MEM-023** | Penolakan otorisasi unduhan untuk akun lisensi expired, suspended, atau revokasi | TCond-MEM-017 | High | RQ-MEM-006 |
| **CI-MEM-024** | Validasi integritas payload dan masa kedaluwarsa secure download token | TCond-MEM-018 | High | RQ-MEM-006 |
| **CI-MEM-025** | Dashboard statistik metrik rujukan afiliasi (klik referral, konversi transaksi) | TCond-MEM-019 | Medium | RQ-MEM-007 |
| **CI-MEM-026** | Kalkulasi dan visualisasi saldo komisi tersedia (available payout balance) | TCond-MEM-019 | Medium | RQ-MEM-007 |
| **CI-MEM-027** | Konfigurasi informasi rekening bank atau e-wallet pencairan dana komisi | TCond-MEM-020 | Medium | RQ-MEM-007 |
| **CI-MEM-028** | Form pengajuan pencairan dana (payout request) dan validasi batas minimum | TCond-MEM-021 | Medium | RQ-MEM-007 |
| **CI-MEM-029** | Katalog materi panduan teknis pada antarmuka Tutorial Knowledge Hub | TCond-MEM-022 | Low | RQ-MEM-008 |
| **CI-MEM-030** | Mekanisme filter kategori produk software pada modul panduan | TCond-MEM-022 | Low | RQ-MEM-008 |
| **CI-MEM-031** | Antarmuka modal dialog pemutar video (integrated video player modal) | TCond-MEM-023 | Low | RQ-MEM-008 |
| **CI-MEM-032** | Tampilan status kosong (empty state) saat hasil pencarian materi tutorial nihil | TCond-MEM-024 | Low | RQ-MEM-008 |

---

## 5. Test Traceability Matrix (TTM)

Matriks keterlacakan pengujian berikut memetakan relasi menyeluruh dan konsisten secara dua arah (*bidirectional traceability*) dari *Software Requirement*, *Feature Set*, *Test Condition*, hingga *Coverage Item*:

| Requirement | Feature Set | Test Condition | Coverage Item |
| :---: | :---: | :---: | :---: |
| RQ-MEM-001 | FS-MEM-001 | TCond-MEM-001 | CI-MEM-001, CI-MEM-002 |
| RQ-MEM-001 | FS-MEM-001 | TCond-MEM-002 | CI-MEM-003 |
| RQ-MEM-001 | FS-MEM-001 | TCond-MEM-003 | CI-MEM-004 |
| RQ-MEM-002 | FS-MEM-002 | TCond-MEM-004 | CI-MEM-005, CI-MEM-008 |
| RQ-MEM-002 | FS-MEM-002 | TCond-MEM-005 | CI-MEM-006 |
| RQ-MEM-002 | FS-MEM-002 | TCond-MEM-006 | CI-MEM-007 |
| RQ-MEM-003 | FS-MEM-003 | TCond-MEM-007 | CI-MEM-009, CI-MEM-010 |
| RQ-MEM-003 | FS-MEM-003 | TCond-MEM-008 | CI-MEM-011 |
| RQ-MEM-003 | FS-MEM-003 | TCond-MEM-009 | CI-MEM-012 |
| RQ-MEM-004 | FS-MEM-004 | TCond-MEM-010 | CI-MEM-013, CI-MEM-014 |
| RQ-MEM-004 | FS-MEM-004 | TCond-MEM-011 | CI-MEM-015 |
| RQ-MEM-004 | FS-MEM-004 | TCond-MEM-012 | CI-MEM-016 |
| RQ-MEM-005 | FS-MEM-005 | TCond-MEM-013 | CI-MEM-017, CI-MEM-018 |
| RQ-MEM-005 | FS-MEM-005 | TCond-MEM-014 | CI-MEM-019 |
| RQ-MEM-005 | FS-MEM-005 | TCond-MEM-015 | CI-MEM-020 |
| RQ-MEM-006 | FS-MEM-006 | TCond-MEM-016 | CI-MEM-021, CI-MEM-022 |
| RQ-MEM-006 | FS-MEM-006 | TCond-MEM-017 | CI-MEM-023 |
| RQ-MEM-006 | FS-MEM-006 | TCond-MEM-018 | CI-MEM-024 |
| RQ-MEM-007 | FS-MEM-007 | TCond-MEM-019 | CI-MEM-025, CI-MEM-026 |
| RQ-MEM-007 | FS-MEM-007 | TCond-MEM-020 | CI-MEM-027, CI-MEM-028 |
| RQ-MEM-007 | FS-MEM-007 | TCond-MEM-021 | CI-MEM-028 |
| RQ-MEM-008 | FS-MEM-008 | TCond-MEM-022 | CI-MEM-029, CI-MEM-030 |
| RQ-MEM-008 | FS-MEM-008 | TCond-MEM-023 | CI-MEM-031 |
| RQ-MEM-008 | FS-MEM-008 | TCond-MEM-024 | CI-MEM-032 |

---

## 6. Test Design Technique Summary

Bagian ini menyajikan teknik perancangan pengujian (*Test Design Techniques*) yang diterapkan pada setiap *Test Condition*, mencakup *Equivalence Partitioning* (EP), *Boundary Value Analysis* (BVA), dan *State Transition Testing* (STT), lengkap dengan *Rationale* ilmiah dan pertimbangan teknis rekayasa perangkat lunak:

| Test Condition ID | Test Design Technique | Rationale |
| :---: | :---: | :--- |
| **TCond-MEM-001** | Equivalence Partitioning | Mengklasifikasikan pasangan data input kredensial ke dalam kelas partisi ekuivalensi valid (email terdaftar aktif dan kata sandi cocok) untuk memastikan autentikasi menghasilkan sesi login yang sah. |
| **TCond-MEM-002** | Equivalence Partitioning | Menguji partisi ekuivalensi invalid (email tidak terdaftar, password tidak cocok, dan format kredensial kosong) guna memverifikasi sistem menolak akses secara aman dengan pesan galat seragam tanpa mengekspos eksistensi akun. |
| **TCond-MEM-003** | Boundary Value Analysis | Menguji batas toleransi ambang nilai diskrit pada mekanisme rate limiter keamanan (kondisi percobaan ke-4: diizinkan, batas maksimum percobaan ke-5: diizinkan, dan batas percobaan ke-6: diblokir HTTP 429 Too Many Requests). |
| **TCond-MEM-004** | Equivalence Partitioning | Mengklasifikasikan data pendaftaran akun baru ke dalam kelas partisi valid (format nama, email unik compliant RFC 5322, dan password terkonfirmasi) untuk memvalidasi keberhasilan registrasi pengguna. |
| **TCond-MEM-005** | Boundary Value Analysis | Menguji batas kritis panjang karakter password registrasi pada nilai ekstrem di sekitar ambang batas minimum: 5 karakter (invalid / ditolak), 6 karakter (nilai batas bawah valid / diterima), dan 7 karakter (valid / diterima). |
| **TCond-MEM-006** | Equivalence Partitioning | Memisahkan partisi basis data antara entitas alamat email yang telah terdaftar sebelumnya (duplicate email class) dan belum terdaftar guna memverifikasi pencegahan redundansi akun secara atomik. |
| **TCond-MEM-007** | Equivalence Partitioning | Menguji partisi ekuivalensi email pemulihan kata sandi yang valid dan aktif terdaftar di sistem untuk memastikan pembangkitan serta pengiriman token reset terenkripsi via SMTP berhasil. |
| **TCond-MEM-008** | Equivalence Partitioning | Menguji partisi ekuivalensi email pemulihan yang tidak terdaftar dalam basis data pengguna guna memastikan penanganan galat aman tanpa membocorkan status registrasi email pengguna. |
| **TCond-MEM-009** | Equivalence Partitioning | Menguji kelas partisi input string tidak sesuai standar format email (sintaks malformed, ketiadaan simbol @, ketiadaan domain, field kosong) guna memverifikasi validasi input pada sisi klien dan server. |
| **TCond-MEM-010** | Equivalence Partitioning | Mengklasifikasikan penerapan kode voucher kupon diskon ke dalam partisi diskon valid (kupon aktif, periode berlaku, kuota tersedia) untuk memverifikasi akurasi matematis pemotongan nominal harga dan penerbitan faktur. |
| **TCond-MEM-011** | Equivalence Partitioning | Menguji kelas partisi kupon diskon invalid (kode kupon salah/fiktif, kupon kedaluwarsa, atau pemakaian melampaui kuota maksimum) untuk memastikan sistem menolak diskon dan mengembalikan harga normal. |
| **TCond-MEM-012** | State Transition Testing | Menguji transisi status transaksi pemesanan checkout produk lisensi dari status awal *Unpaid/Pending Invoice* menuju status *Paid/Settled* setelah notifikasi webhook simulasi pembayaran diterima, serta transisi ke *Expired* saat melewati batas waktu bayar. |
| **TCond-MEM-013** | Equivalence Partitioning | Mengklasifikasikan kondisi lisensi perangkat ke dalam partisi lisensi berstatus aktif dan kuota slot mesin kosong untuk memastikan operasi pengikatan Hardware ID (Machine ID Binding) berjalan sukses. |
| **TCond-MEM-014** | State Transition Testing | Menguji siklus transisi status mesin perangkat lisensi: status *Bound* (terikat pada Mesin A) berpindah ke status *Unbound/Available* saat perintah pelepasan dieksekusi, lalu bertransisi kembali ke status *Bound* pada Mesin B (rebind) secara konsisten. |
| **TCond-MEM-015** | Boundary Value Analysis | Menguji nilai batas kuota maksimal pengikatan perangkat perangkat keras (misal batas kuota $N=1$ perangkat: pengikatan ke-1 berhasil, pengikatan ke-2 ditolak karena melebihi kapasitas kuota) dan pengujian lisensi pada batas tanggal kedaluwarsa. |
| **TCond-MEM-016** | Equivalence Partitioning | Mengklasifikasikan hak akses download ke dalam partisi lisensi berstatus valid dan aktif untuk memastikan sistem menerbitkan tautan unduhan binary software yang sah. |
| **TCond-MEM-017** | State Transition Testing | Menguji perubahan hak unduh perangkat lunak berdasarkan mutasi status lisensi produk: transisi status lisensi dari *Active* (unduhan diizinkan) menjadi *Expired* atau *Revoked/Suspended* (unduhan diblokir otomatis). |
| **TCond-MEM-018** | Boundary Value Analysis | Menguji batas masa berlaku waktu (*time-to-live*) token unduhan temporer terenkripsi (sesaat sebelum $T_{\text{expire}}$: unduhan berhasil diakses; tepat setelah $T_{\text{expire}}$: tautan kedaluwarsa dan unduhan ditolak dengan HTTP 403/410). |
| **TCond-MEM-019** | Equivalence Partitioning | Menguji kelas partisi pelaporan metrik kemitraan afiliasi (pencatatan log klik referral unik dan kalkulasi akumulasi komisi dari transaksi terkonfirmasi) untuk memvalidasi integritas data dashboard afiliasi. |
| **TCond-MEM-020** | Boundary Value Analysis | Menguji nilai ambang batas minimal saldo penarikan komisi (misal minimum Rp 50.000): pengujian tepat pada nilai batas minimum (Rp 50.000: pengajuan berhasil diproses) dan di atas nilai minimum (Rp 50.001: berhasil). |
| **TCond-MEM-021** | Boundary Value Analysis | Menguji nilai batas bawah penolakan pencairan saldo komisi: pengujian pada batas kritis tepat di bawah ambang minimum (Rp 49.999: ditolak sistem) dan saldo nol (Rp 0: form pencairan dinonaktifkan/ditolak). |
| **TCond-MEM-022** | Equivalence Partitioning | Mengklasifikasikan kueri pencarian materi panduan dan seleksi kategori software ke dalam partisi kategori yang tersedia untuk memastikan daftar tutorial tersaring secara presisi. |
| **TCond-MEM-023** | State Transition Testing | Menguji transisi status antarmuka komponen pemutar video: status awal *Modal Closed*, bertransisi menjadi *Modal Opened & Video Loaded* saat tombol panduan ditekan, dan bertransisi kembali ke *Modal Closed & Playback Stopped* saat tombol tutup ditekan. |
| **TCond-MEM-024** | Equivalence Partitioning | Menguji kelas partisi pencarian data nir-hasil (kata kunci tidak relevan atau kategori tanpa artikel) guna memverifikasi penanganan antarmuka responsif melalui tampilan *empty state* yang informatif. |

# DOKUMEN PRE-LAB MODUL 2
## PRAKTIKUM PENJAMINAN KUALITAS PERANGKAT LUNAK (PKPL)
### TEST DESIGN SPECIFICATION (TDS) & TEST TRACEABILITY MATRIX (TTM)
**Studi Kasus:** Online Course Registration System  
**Standar Acuan:** ISO/IEC/IEEE 29119-3 & ISO/IEC/IEEE 29119-4

---

### IDENTITAS MAHASISWA
- **Nama Mahasiswa** : Wiji Fiko Teren
- **NIM** : 202310370311437
- **Kelas** : Informatika AD / Penjaminan Kualitas Perangkat Lunak D
- **Program Studi** : Informatika
- **Fakultas** : Fakultas Teknik
- **Perguruan Tinggi** : Universitas Muhammadiyah Malang (UMM)
- **Tahun Akademik** : 2024/2025

---

## 1. DESKRIPSI STUDI KASUS & KONTEKS SISTEM

### 1.1 Deskripsi Kasus
Sistem Pendaftaran Kursus Daring (*Online Course Registration System*) dirancang untuk memfasilitasi mahasiswa dalam mendaftar mata kuliah yang tersedia serta meninjau riwayat mata kuliah yang telah berhasil didaftarkan. Berdasarkan spesifikasi Modul 2 Praktikum PKPL Informatika UMM (halaman 15), sistem ini mencakup dua fungsionalitas utama (*core functionalities*):

1. **Fungsionalitas Pertama (Registrasi Kursus / Course Registration):**  
   Memungkinkan mahasiswa untuk melakukan pendaftaran pada mata kuliah yang tersedia dalam katalog sistem. Dalam proses registrasi, sistem wajib menerapkan mekanisme validasi dan pembatasan:
   - Sistem harus mencegah pendaftaran pada mata kuliah yang kuotanya telah mencapai kapasitas maksimum (*maximum capacity limit enforcement*).
   - Sistem harus mencegah mahasiswa mendaftar pada mata kuliah yang sama lebih dari satu kali (*duplicate registration prevention*).

2. **Fungsionalitas Kedua (Peninjauan Kursus Terdaftar / Registered Course Review):**  
   Memungkinkan mahasiswa untuk melihat daftar lengkap mata kuliah yang telah berhasil didaftarkan (*registered courses list*).
   - Apabila mahasiswa belum memiliki mata kuliah yang terdaftar (kondisi kosong/nol data), sistem harus menampilkan pesan informatif yang sesuai (*appropriate message*) yang menyatakan bahwa tidak ada catatan registrasi yang tersedia (*no registration records are available*).

---

## 2. TEST DESIGN SPECIFICATION (TDS)

### 2.1 Requirements
Berdasarkan analisis fungsionalitas di atas, didefinisikan 4 (empat) kebutuhan perangkat lunak (*Software Requirements*) spesifik sebagai berikut:

- **RQ-001:** *The system shall allow eligible students to register for an available course with remaining capacity.*  
  (Sistem harus mengizinkan mahasiswa yang memenuhi syarat untuk mendaftar pada mata kuliah yang masih memiliki sisa kuota kapasitas).
- **RQ-002:** *The system shall prevent students from registering for a course that has reached its maximum capacity.*  
  (Sistem harus menolak dan mencegah pendaftaran mahasiswa pada mata kuliah yang telah mencapai batas kapasitas maksimum).
- **RQ-003:** *The system shall prevent students from registering for the same course twice (prevent duplicate registration).*  
  (Sistem harus mendeteksi dan mencegah mahasiswa mendaftar pada mata kuliah yang sama lebih dari satu kali).
- **RQ-004:** *The system shall allow students to view the list of their successfully registered courses, and display an appropriate notification message when no registration records are available.*  
  (Sistem harus mengizinkan mahasiswa melihat daftar mata kuliah yang berhasil didaftarkan, serta menampilkan pesan yang sesuai ketika belum ada catatan pendaftaran).

---

### 2.2 Feature Sets
Sesuai dengan hierarki ISO/IEC/IEEE 29119-3, *Feature Sets* mengelompokkan fitur-fitur terkait untuk menetapkan ruang lingkup dan prioritas pengujian:

#### FS-001 – Course Registration
- **Objective:** Mengelola dan memvalidasi transaksi pendaftaran mata kuliah oleh mahasiswa, mencakup verifikasi ketersediaan kelas, kapasitas kuota maksimum, dan integritas data (mencegah duplikasi).
- **Priority:** High
- **Traceability:** RQ-001, RQ-002, RQ-003

#### FS-002 – Registered Course Review
- **Objective:** Mengelola penayangan daftar mata kuliah yang telah berhasil didaftarkan oleh mahasiswa, termasuk penyediaan umpan balik antarmuka (*empty state handling*) apabila belum ada data registrasi.
- **Priority:** High
- **Traceability:** RQ-004

---

### 2.3 Test Conditions
*Test Conditions* diturunkan dari *Test Basis* untuk menguji skenario valid (*positive testing*), skenario pembatasan (*boundary/negative testing*), dan penanganan galat/state khusus.

| ID | Feature Set | Description | Priority | Traceability |
| :--- | :--- | :--- | :--- | :--- |
| **TCond-001** | FS-001 | Register for an available course with valid student details and remaining capacity | High | RQ-001 |
| **TCond-002** | FS-001 | Register for a course that has reached its maximum capacity | High | RQ-002 |
| **TCond-003** | FS-001 | Register for a course at the exact capacity boundary (last available seat) | High | RQ-001, RQ-002 |
| **TCond-004** | FS-001 | Register for a course already registered by the same student (duplicate registration) | High | RQ-003 |
| **TCond-005** | FS-001 | Register for a course with invalid or non-existent course identifier | Medium | RQ-001 |
| **TCond-006** | FS-002 | View registered courses when the student has one or more active registrations | High | RQ-004 |
| **TCond-007** | FS-002 | View registered courses when the student has zero registered courses (empty state) | Medium | RQ-004 |

---

### 2.4 Coverage Items
*Coverage Items* mengidentifikasi atribut, entitas, aturan bisnis (*business rules*), atau elemen sistem yang harus diuji secara terperinci untuk memenuhi *Test Condition*.

| ID | Description | Related Test Condition | Priority | Traceability |
| :--- | :--- | :--- | :--- | :--- |
| **CI-001** | Course availability & remaining seat quota validation | TCond-001 | High | RQ-001 |
| **CI-002** | Maximum capacity rejection enforcement | TCond-002 | High | RQ-002 |
| **CI-003** | Course capacity boundary threshold ($n = \text{Max} - 1 \rightarrow \text{Max}$) | TCond-003 | High | RQ-001, RQ-002 |
| **CI-004** | Student-course pair uniqueness validation (duplicate check) | TCond-004 | High | RQ-003 |
| **CI-005** | Course ID validity and existence check | TCond-005 | Medium | RQ-001 |
| **CI-006** | Populated registered course list retrieval & rendering | TCond-006 | High | RQ-004 |
| **CI-007** | Empty registration record notification message display | TCond-007 | Medium | RQ-004 |

---

## 3. TEST TRACEABILITY MATRIX (TTM)

Matriks Ketertelusuran Pengujian (*Test Traceability Matrix*) memastikan keterhubungan dua arah (*bidirectional traceability*) antara Kebutuhan Perangkat Lunak (*Requirements*), Himpunan Fitur (*Feature Sets*), Kondisi Uji (*Test Conditions*), dan Butir Cakupan (*Coverage Items*) sesuai format standar template Modul 2 Praktikum PKPL.

| Requirement | Feature Set | Test Condition | Coverage Item |
| :--- | :--- | :--- | :--- |
| **RQ-001** | FS-001 | TCond-001 | CI-001 |
| **RQ-001** | FS-001 | TCond-003 | CI-003 |
| **RQ-001** | FS-001 | TCond-005 | CI-005 |
| **RQ-002** | FS-001 | TCond-002 | CI-002 |
| **RQ-002** | FS-001 | TCond-003 | CI-003 |
| **RQ-003** | FS-001 | TCond-004 | CI-004 |
| **RQ-004** | FS-002 | TCond-006 | CI-006 |
| **RQ-004** | FS-002 | TCond-007 | CI-007 |

---

## 4. TEST DESIGN TECHNIQUE SUMMARY

Tabel ringkasan teknik perancangan pengujian (*Test Design Techniques*) yang diterapkan untuk setiap *Test Condition*, didukung dengan dasar pemikiran ilmiah (*scientific rationale*) berdasarkan standar pengujian perangkat lunak ISO/IEC/IEEE 29119-4.

| Test Condition ID | Test Design Technique | Rationale |
| :--- | :--- | :--- |
| **TCond-001** | Equivalence Partitioning | Mengklasifikasikan domain kapasitas kursus ke dalam partisi ekuivalensi valid di mana jumlah pendaftar saat ini kurang dari kapasitas maksimum ($\text{enrolled} < \text{capacity}$), untuk memverifikasi keberhasilan registrasi normal. |
| **TCond-002** | Equivalence Partitioning | Mengklasifikasikan domain kapasitas ke dalam partisi invalid di mana jumlah pendaftar telah mencapai atau melebihi batas kuota ($\text{enrolled} \ge \text{capacity}$), memastikan sistem menolak pendaftaran tambahan. |
| **TCond-003** | Boundary Value Analysis | Menguji nilai batas kritis kapasitas kursus tepat pada titik transisi limit: nilai tepat sebelum batas penuh ($\text{capacity} - 1$, kursi terakhir yang valid) dan tepat pada batas penuh ($\text{capacity}$, kursi tertutup) untuk mencegah galat *off-by-one*. |
| **TCond-004** | Equivalence Partitioning | Mengklasifikasikan status pendaftaran mahasiswa ke dalam partisi unik (*first-time enrollment*) dan partisi duplikat (*already enrolled in the same course*), guna menjamin penegakan aturan integritas relasi mahasiswa-kursus. |
| **TCond-005** | Equivalence Partitioning | Membagi masukan identitas kursus (*Course Identifier*) ke dalam kelas partisi ID yang valid/terdaftar dalam katalog dan kelas partisi ID tidak valid/tidak ditemukan pada pangkalan data sistem. |
| **TCond-006** | Equivalence Partitioning | Mempartisi himpunan catatan registrasi mahasiswa ke dalam kelas non-kosong ($\text{records} \ge 1$), memverifikasi fungsi pemanggilan data (*query*) dan penyajian daftar mata kuliah terdaftar secara akurat. |
| **TCond-007** | Boundary Value Analysis | Menguji nilai batas bawah absolut dari catatan registrasi ($\text{records} = 0$), guna memverifikasi bahwa antarmuka sistem secara eksplisit menampilkan pesan notifikasi khusus dan bukan *blank page* atau *unhandled exception*. |

---

## 5. ANALISIS DAN JUSTIFIKASI TEKNIS PENGUJIAN

### 5.1 Landasan Teoretis Equivalence Partitioning (EP)
Berdasarkan ISO/IEC/IEEE 29119-4, *Equivalence Partitioning* adalah teknik pengujian *black-box* di mana domain input dan state sistem dibagi menjadi beberapa partisi data yang diasumsikan diproses dengan cara yang sama oleh perangkat lunak. Pemilihan satu perwakilan nilai uji dari setiap kelas partisi sudah cukup untuk merepresentasikan perilaku seluruh elemen dalam kelas tersebut.
- **Partisi Valid Kuota Kursus:** Sisa kursi $> 0$. Hasil yang diharapkan: Pendaftaran berhasil, counter kapasitas bertambah 1.
- **Partisi Invalid Kuota Kursus:** Sisa kursi $= 0$. Hasil yang diharapkan: Pendaftaran ditolak, muncul pesan kesalahan "Course capacity full".
- **Partisi Duplikasi:** Mahasiswa telah terdaftar pada Course ID $X$. Hasil yang diharapkan: Pendaftaran ditolak, muncul peringatan "Already registered for this course".

### 5.2 Landasan Teoretis Boundary Value Analysis (BVA)
BVA berfokus pada pengujian nilai-nilai di sekitar batas partisi ekuivalensi, karena secara empiris cacat perangkat lunak (*software defects*) paling sering terkonsentrasi di batas parameter (misalnya penggunaan operator pembanding logika `<` versus `<=`).
- Pada kapasitas kursus dengan nilai limit $K$:
  - Titik $K - 1$: Batas kursi terakhir yang masih tersedia (berhasil didaftarkan).
  - Titik $K$: Batas tepat penuh setelah registrasi terakhir (status berubah menjadi *full*).
  - Titik $K + 1$: Percobaan registrasi saat kelas telah penuh (harus ditolak secara tegas).
- Pada jumlah riwayat kursus terdaftar:
  - Titik $0$: Batas bawah non-negatif. Sistem memicu tampilan pesan informatif (*empty state*).
  - Titik $1$: Batas bawah himpunan berisi. Sistem memicu rendering tabel/kartu kursus terdaftar.

---
*Dokumen ini disusun sebagai luaran resmi Pre-Lab Modul 2 Praktikum Penjaminan Kualitas Perangkat Lunak (PKPL), Program Studi Informatika, Fakultas Teknik, Universitas Muhammadiyah Malang.*

# PANDUAN DEMO, TANYA JAWAB, DAN RUBRIK PENILAIAN MODUL 2 PKPL
## STUDI KASUS: APPCENTER OF ZIQVA LABS (ROLE: MEMBER) & PRE-LAB COURSE REGISTRATION

Panduan ini disusun untuk membantu **Wiji Fiko Teren (NIM: 202310370311437)** dalam mempresentasikan hasil pengerjaan **Modul 2: Test Design & Requirements Traceability** berbasis standar **ISO/IEC/IEEE 29119-3** kepada Asisten Laboratorium Pengujian Kualitas Perangkat Lunak (PKPL) Informatika Universitas Muhammadiyah Malang.

---

### 1. Ringkasan Dokumen & Luaran yang Diserahkan
| No. | Nama Dokumen / Berkas | Format | Deskripsi / Peruntukan |
| :---: | :--- | :---: | :--- |
| 1 | `Modul 2/TDS-TTM-MOD2-202310370311437.docx` | DOCX | Berkas resmi Modul 2 hasil pengisian langsung template asisten lab (`template_modul_2.docx`) mencakup 8 Fitur Member AppCenter V2. |
| 2 | `Modul 2/TDS_TTM_APPCENTER_MEMBER_202310370311437.docx` | DOCX | Berkas resmi Modul 2 Lab Session dengan tipografi akademik UMM lengkap (Margin 4-4-3-3 cm, Times New Roman 12 pt, Spasi 1.5). |
| 3 | `Modul 2/TEST_DESIGN_SPEC_APPCENTER_MEMBER.md` | Markdown | Dokumentasi komprehensif TDS, TTM, dan Technique Summary untuk peran Member AppCenter V2. |
| 4 | `Modul 2/TDS_TTM_PRE_LAB_202310370311437.docx` | DOCX | Berkas resmi Modul 2 Pre-Lab (*Online Course Registration System*) sesuai template asisten. |
| 5 | `Modul 2/PRE_LAB_ONLINE_COURSE_REGISTRATION.md` | Markdown | Dokumentasi lengkap tahap Pre-Lab (*Online Course Registration System*). |

---

### 2. Strategi Menjawab Pertanyaan Asisten Sesuai Rubrik Penilaian (Halaman 17)

Evaluasi Modul 2 memiliki 4 komponen penilaian dengan total bobot 100%:
1. **Test Design Specification (Bobot 35%)**
2. **Test Traceability Matrix (Bobot 30%)**
3. **Kualitas Dokumentasi (Bobot 15%)**
4. **Demonstrasi dan Penjelasan (Bobot 20%)**

---

#### A. Komponen 1: Test Design Specification (TDS) — Bobot 35%
- **Pertanyaan Asisten:**  
  *"Bagaimana Anda mendekomposisi kebutuhan perangkat lunak (Software Requirements) menjadi Feature Sets dan Test Conditions?"*
- **Jawaban Langsung & Tegas:**  
  1. **Dari Test Basis ke Requirements**: Mengacu pada *Software Requirements* dan *Test Plan Modul 1*, setiap kapabilitas peran Member diformulasikan ke dalam pernyataan kebutuhan atomik (`RQ-MEM-001` hingga `RQ-MEM-008`).
  2. **Pengelompokan ke Feature Sets**: Kebutuhan dengan domain fungsionalitas yang kohesif dikelompokkan ke dalam satu set fitur terstruktur (`FS-MEM-001` hingga `FS-MEM-008`) dengan penentuan objektif pengujian dan prioritas (*High, Medium, Low*) berdasarkan tingkat risiko bisnis pada Modul 1.
  3. **Derivasi Kondisi Pengujian (Test Conditions)**: Dari setiap Feature Set, kondisi pengujian diturunkan secara sistematis mencakup tiga kategori skenario:
     - Skenario positif (*Valid Input & Normal Path*)
     - Skenario batas (*Boundary & Edge Case*, misalnya panjang password tepat 6 karakter atau kuota 100%)
     - Skenario negatif (*Invalid Input & Error Handling*, misalnya percobaan login ke-6 saat terblokir atau unbind HWID saat lisensi kedaluwarsa).

---

#### B. Komponen 2: Test Traceability Matrix (TTM) — Bobot 30%
- **Pertanyaan Asisten:**  
  *"Mengapa TTM penting dalam siklus SQA dan bagaimana Anda membuktikan bahwa ketertelusuran dokumen Anda 100% konsisten?"*
- **Jawaban Langsung & Tegas:**  
  1. **Tujuan TTM**: Berdasarkan ISO/IEC/IEEE 29119-3, TTM berfungsi menjamin *bidirectional traceability* (ketertelusuran dua arah) agar tidak ada kebutuhan klien yang terlewat dari pengujian (*gap analysis*), serta tidak ada kondisi uji fiktif yang tidak memiliki dasar kebutuhan (*gold plating*).
  2. **Bukti Konsistensi**:
     - Setiap item kebutuhan (`RQ-MEM-xxx`) memiliki minimal 1 Feature Set (`FS-MEM-xxx`).
     - Setiap Feature Set memiliki minimal 2–4 Test Condition (`TCond-MEM-xxx`).
     - Setiap Test Condition terhubung langsung ke Coverage Item (`CI-MEM-xxx`).
     - Tidak ada *orphan item* (kondisi uji tanpa kebutuhan) maupun *untested requirement* (kebutuhan tanpa kondisi uji). Seluruh 8 fitur in-scope memiliki ketertelusuran penuh.

---

#### C. Komponen 3: Kualitas Dokumentasi & Kepatuhan Standar — Bobot 15%
- **Pertanyaan Asisten:**  
  *"Format dan konvensi penomoran apa yang Anda terapkan pada dokumen ini?"*
- **Jawaban Langsung & Tegas:**  
  1. **Struktur Standar**: Mematuhi hierarki ISO/IEC/IEEE 29119-3 yang mencakup Bagian 1 (Requirements), Bagian 2 (Feature Sets), Bagian 3 (Test Conditions), Bagian 4 (Coverage Items), Bagian 5 (Test Traceability Matrix), dan Bagian 6 (Test Design Technique Summary).
  2. **Konvensi ID Unik**:
     - `RQ-MEM-001` s/d `RQ-MEM-008` untuk Kebutuhan Member.
     - `FS-MEM-001` s/d `FS-MEM-008` untuk Kumpulan Fitur.
     - `TCond-MEM-001` s/d `TCond-MEM-024` untuk Kondisi Pengujian.
     - `CI-MEM-001` s/d `CI-MEM-032` untuk Item Cakupan.
  3. **Tipografi Akademik UMM**: Kertas A4, batas tepi halaman 4 cm kiri, 4 cm atas, 3 cm kanan, 3 cm bawah (4-4-3-3 cm), jenis huruf Times New Roman ukuran 12 pt, spasi 1.5, dan pewarnaan header tabel standar `#D9E1F2`.

---

#### D. Komponen 4: Demonstrasi & Penjelasan Teknik Pengujian — Bobot 20%
- **Pertanyaan Asisten:**  
  *"Mengapa Anda memilih Equivalence Partitioning (EP), Boundary Value Analysis (BVA), atau State Transition Testing (STT) untuk kondisi uji tertentu?"*
- **Contoh Kasus & Jawaban:**
  1. **Equivalence Partitioning (EP) pada Format Email & Kredensial (TCond-MEM-001 & TCond-MEM-004)**:  
     *Alasan*: Domain input string email tak hingga dipartisi menjadi dua kelas ekuivalen: partisi valid (format RFC 5322 terdaftar) dan partisi tidak valid (format salah / belum terdaftar). Menguji satu perwakilan dari setiap kelas memberikan efisiensi uji tanpa redundansi.
  2. **Boundary Value Analysis (BVA) pada Batas Minimal Kata Sandi (TCond-MEM-005)**:  
     *Alasan*: Kerusakan perangkat lunak paling sering terjadi di area perbatasan. Panjang kata sandi dipersyaratkan minimal 6 karakter ($L \ge 6$). Pengujian dilakukan pada titik $min-1 = 5$ karakter (ditolak) dan $min = 6$ karakter (diterima).
  3. **Boundary Value Analysis (BVA) pada Rate Limiting Brute Force (TCond-MEM-002)**:  
     *Alasan*: Limit percobaan login salah dibatasi 5 kali dalam 15 menit. Pengujian mengevaluasi request ke-5 ($max$, tetap direspons 401 Unauthorized normal) dan request ke-6 ($max+1$, langsung diblokir dengan respons 429 Too Many Requests).
  4. **State Transition Testing (STT) pada Manajemen Lisensi & Rebind HWID (TCond-MEM-013 & TCond-MEM-014)**:  
     *Alasan*: Lisensi perangkat lunak memiliki mesin status finite (*Finite State Machine*): `UNBOUND` $\rightarrow$ `BOUND` $\rightarrow$ `UNBOUND` $\rightarrow$ `EXPIRED`. Pengujian memverifikasi bahwa aksi rebind hanya diizinkan pada status `BOUND` aktif dan ditolak saat status lisensi `EXPIRED`.

---

### 3. Matriks Cepat 8 Fitur Member AppCenter V2 untuk Demo
| ID RQ | Fitur Member | Feature Set | Jml TCond | Prioritas | Teknik Utama |
| :---: | :--- | :---: | :---: | :---: | :--- |
| `RQ-MEM-001` | Login Member | `FS-MEM-001` | 3 | High | EP, BVA (Rate Limiting) |
| `RQ-MEM-002` | Register Member | `FS-MEM-002` | 3 | High | EP, BVA (Password min 6) |
| `RQ-MEM-003` | Forgot Password | `FS-MEM-003` | 3 | Medium | EP (Format & Token Expiry) |
| `RQ-MEM-004` | Order & Checkout | `FS-MEM-004` | 4 | High | EP, BVA (Kupon Diskon) |
| `RQ-MEM-005` | Lisensi & Rebind HWID | `FS-MEM-005` | 3 | High | EP, State Transition Testing |
| `RQ-MEM-006` | Download Center | `FS-MEM-006` | 2 | High | EP (Validitas Lisensi & Token) |
| `RQ-MEM-007` | Portal Afiliasi & Payout | `FS-MEM-007` | 3 | Medium | EP, BVA (Ambang Minimum Payout) |
| `RQ-MEM-008` | Tutorial Hub & Video | `FS-MEM-008` | 3 | Low | EP (Kategori & Modal Video) |

---

### 4. Ringkasan Kasus Pre-Lab (Online Course Registration)
Jika asisten menanyakan pengerjaan tahap Pre-Lab:
- **Objek Kasus**: Pendaftaran mata kuliah daring (*Online Course Registration System*).
- **2 Fitur Inti**:
  1. *Course Registration*: Pendaftaran kelas dengan validasi kuota kapasitas maksimum dan pencegahan pendaftaran ganda (*duplicate registration*).
  2. *Registered Course Review*: Penayangan daftar mata kuliah terdaftar dan penanganan tampilan kondisi kosong (*empty state notification*).
- **Hasil**: 4 Kebutuhan (`RQ-001` s/d `RQ-004`), 2 Feature Sets (`FS-001` & `FS-002`), 7 Kondisi Uji (`TCond-001` s/d `TCond-007`), 7 Coverage Items (`CI-001` s/d `CI-007`), serta TTM terintegrasi.

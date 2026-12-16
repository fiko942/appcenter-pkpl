import docx, os
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from PIL import Image
BASE='/home/hatch/workspace/pkpl-modul6'; EV=f'{BASE}/local/evidence'
# crop lighthouse panel (right side) for readability
for name in ['lighthouse-login-run1-score','lighthouse-login-run3-score','lighthouse-dashboard-run1-score','lighthouse-dashboard-run2-score','lighthouse-dashboard-run1-metrics']:
    im=Image.open(f'{EV}/{name}.jpg'); w,h=im.size
    im.crop((int(0.565*w),int(0.10*h),w,int(0.80*h))).save(f'{EV}/crop-{name}.jpg',quality=92)
d=docx.Document(f'{BASE}/Non-Functional_Web_Testing_Template.docx')
body=d.element.body
for el in list(body)[31:-1]: body.remove(el)
d.paragraphs[14].text='Lab Session Modul 6: AppCenter Ziqva Labs (Lokal — Lighthouse)'
tbl=d.tables[0]
for line in ['Wiji Fiko Teren','NIM 202310370311437','Informatika AD / PKPL D — Universitas Muhammadiyah Malang','']:
    p=OxmlElement('w:p'); tbl._tbl.addprevious(p); par=Paragraph(p,d)
    par.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=par.add_run(line); r.font.size=Pt(12)
tblPr=tbl._tbl.tblPr
for e in tblPr.findall(qn('w:tblpPr')): tblPr.remove(e)
tbl.rows[1].cells[0].text='1'; tbl.rows[1].cells[1].text='Wiji Fiko Teren (202310370311437)'
tbl.rows[1].cells[2].text='Lab Session Modul 6: performance testing Lighthouse (Performance, Desktop) pada proyek web sendiri yang berjalan lokal (AppCenter di http://localhost:4829 dengan MySQL lokal DBngin), dokumentasi template resmi.'
def shade(c,color='D9E2F3'):
    tcPr=c._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:fill'),color); tcPr.append(sh)
def H(t,l=1): return d.add_heading(t,level=l)
def P(t):
    p=d.add_paragraph(); p.add_run(t); return p
def bullets(items):
    for it in items:
        par=d.add_paragraph(); par.paragraph_format.left_indent=Inches(0.25); par.add_run('•  '+it)
def table(headers,rows):
    t=d.add_table(rows=1,cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    tblPr=t._tbl.tblPr; borders=OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        e=OxmlElement(f'w:{edge}'); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'6'); e.set(qn('w:color'),'B0B0B0'); borders.append(e)
    tblPr.append(borders)
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=h; shade(c)
        for par in c.paragraphs:
            for r in par.runs: r.bold=True
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row): cells[i].text=str(v)
    d.add_paragraph(); return t
def img(path,caption,width=5.6):
    p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path,width=Inches(width))
    c=d.add_paragraph(); c.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=c.add_run(caption); r.italic=True; r.font.size=Pt(9)
_pb=d.add_paragraph(); _pb.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
H('GENERAL INFORMATION')
table(['Item','Keterangan'],[
 ['Nama penguji','Wiji Fiko Teren'],
 ['NIM / Kelas','202310370311437 (ganjil) / Informatika AD — PKPL D'],
 ['Nama proyek','AppCenter Ziqva Labs — marketplace/store lisensi & download software (scope pengujian PKPL: Member)'],
 ['URL proyek (lokal)','http://localhost:4829/ — halaman login http://localhost:4829/#/member/login dan dashboard Member http://localhost:4829/#/member/dashboard'],
 ['Link dokumentasi proyek','https://github.com/fiko942/appcenter-pkpl (repo dokumentasi & pengujian PKPL AppCenter)'],
 ['Jenis pengujian','Performance testing (page speed) proyek web sendiri — Lab Session Modul 6, versi lokal'],
 ['Tool','Lighthouse bawaan Chrome DevTools (tab Lighthouse), kategori Performance, mode Navigation, Device Desktop — dipilih karena proyek dijalankan lokal, sesuai ketentuan Modul 6 hlm. 19 (hosted = Pingdom, lokal = Lighthouse)'],
 ['Lingkungan','MacBook Air (Apple Silicon), Google Chrome, Node.js v26.14.0, server Express (dist/server.js) port 4829, database MySQL 8.4.7 lokal via DBngin (database appcenter_pkpl)'],
 ['Tanggal pengujian','16 Desember 2026, sekitar 22.26–22.33 WIB (3 run per halaman, diambil median)'],
])
P('Pada Lab Session ini proyek AppCenter dijalankan secara lokal di http://localhost:4829, sehingga tool yang sesuai ketentuan Modul 6 adalah Lighthouse, bukan Pingdom. Database online proyek sedang down/tidak dapat diakses, jadi digunakan MySQL lokal (DBngin, MySQL 8.4.7, port 3306) sebagai pengganti: database appcenter_pkpl dibuat, skema Prisma (40 model) diterapkan ke database lokal, lalu diisi seed demo minimal (1 akun Member demo, 1 admin demo, 1 kategori, 3 produk katalog) agar halaman login dan dashboard Member berfungsi. Yang dimigrasi adalah struktur/skema plus data seed demo, bukan data production, karena database online tidak dapat diakses untuk diekspor. Konfigurasi lokal diberikan lewat environment variable saat menjalankan server (DATABASE_URL lokal dan PORT=4829) tanpa mengubah file .env asli. Login Member demo terverifikasi berhasil ("Login berhasil", redirect ke dashboard) dan dashboard Member terbuka normal sebelum pengujian Lighthouse.')
P('Catatan kejujuran hasil: skor Lighthouse lokal cenderung lebih tinggi daripada kondisi production karena tidak ada latensi jaringan internet (server dan browser di mesin yang sama), walaupun Lighthouse Desktop tetap menerapkan simulasi throttling jaringan (RTT 40 ms, throughput 10.240 Kbps) dan CPU tanpa perlambatan (multiplier 1). Angka absolutnya karena itu tidak dapat dibandingkan mentah-mentah dengan hasil Pingdom production; yang dibandingkan adalah pola metrik dan bottleneck-nya.')
H('TESTING SUMMARY')
P('Setiap halaman diuji 3 kali (run 1–3) dan nilai median dipakai sebagai hasil utama. Run pertama dashboard jauh lebih lambat (skor 71, FCP/LCP 2,6 detik) dibanding run 2–3 (98 dan 99); pola ini konsisten dengan kondisi cold start (cache dingin dan kompilasi awal Tailwind CDN di browser) pada run pertama setelah login, lalu stabil pada run berikutnya. Median dipilih agar satu run cold start tidak mendominasi kesimpulan, dan ketiga run tetap dilaporkan apa adanya.')
table(['Halaman','Skor Performance (run 1 / 2 / 3)','Median','FCP median','LCP median','TBT median','CLS median','Speed Index median'],[
 ['Login Member (/#/member/login)','100 / 99 / 100','100','0,59 detik','0,59 detik','0 ms','0','0,69 detik'],
 ['Dashboard Member (/#/member/dashboard)','71 / 98 / 99','98','0,57 detik','0,57 detik','0 ms','0,004','1,54 detik'],
])
P('Kedua halaman memperoleh skor median kategori hijau (90–100): login 100 dan dashboard 98. FCP dan LCP median keduanya di bawah 0,6 detik, Total Blocking Time 0 ms, dan CLS nyaris nol (login 0; dashboard 0,004), yang berarti halaman cepat tampil, tidak ada long task yang memblokir interaksi, dan layout stabil. Speed Index dashboard (median 1,54 detik) lebih lambat daripada login (0,69 detik) karena konten dashboard terisi bertahap setelah data Member dimuat, walaupun FCP/LCP-nya sama cepat.')
H('TESTING DETAILS')
H('Hasil per run',2)
table(['Halaman / Run','Skor','FCP','LCP','TBT','CLS','Speed Index','Total byte weight','Request'],[
 ['Login — run 1','100','594 ms','594 ms','0 ms','0','683 ms','2,94 MB','16'],
 ['Login — run 2','99','685 ms','685 ms','0 ms','0','838 ms','2,94 MB','16'],
 ['Login — run 3','100','593 ms','593 ms','0 ms','0','687 ms','2,94 MB','16'],
 ['Login — median','100','594 ms','594 ms','0 ms','0','687 ms','2,94 MB','16'],
 ['Dashboard — run 1 (cold start)','71','2.622 ms','2.622 ms','0 ms','0,004','2.622 ms','2,79 MB','12'],
 ['Dashboard — run 2','98','561 ms','561 ms','0 ms','0,004','1.543 ms','2,79 MB','12'],
 ['Dashboard — run 3','99','565 ms','565 ms','0 ms','0,004','1.145 ms','2,79 MB','12'],
 ['Dashboard — median','98','565 ms','565 ms','0 ms','0,004','1.543 ms','2,79 MB','12'],
])
H('Page Size and Elements',2)
P('Total byte weight median: login 2,94 MB (16 request) dan dashboard 2,79 MB (12 request). Distribusi resource (run median):')
table(['Resource Type','Login — request','Login — ukuran','Dashboard — request','Dashboard — ukuran'],[
 ['Script (JavaScript)','2','2.718 KB (92,4%)','2','2.718 KB (97,3%)'],
 ['Stylesheet (CSS)','4','66 KB','4','66 KB'],
 ['Image','2','150 KB','1','1 KB'],
 ['Document (HTML)','1','3 KB','1','3 KB'],
 ['Other','7','4 KB','4','4 KB'],
 ['Total','16','2.940 KB','12','2.792 KB'],
])
P('Sama seperti temuan Pingdom pada versi production, ukuran halaman didominasi JavaScript: bundle SPA sekitar 2,72 MB (92–97% total byte weight), sedangkan HTML awal hanya sekitar 3 KB sebagai shell. Jumlah request sedikit (12–16), sehingga overhead koneksi kecil dan halaman tetap cepat di lokal. Sebagian resource berasal dari pihak ketiga (3 request, sekitar 128 KB, terutama cdn.tailwindcss.com), yang berarti Tailwind CSS masih dimuat dari CDN runtime dan dikompilasi di browser — salah satu penyumbang lambatnya run pertama (cold start) dashboard.')
H('Number of Requests',2)
P('Login memuat 16 request dan dashboard 12 request. Perbedaan utamanya ada pada image (login 2 request/150 KB untuk ilustrasi halaman login, dashboard 1 request/1 KB) dan request "other" (login 7, dashboard 4, termasuk pemanggilan API/session). Script dan stylesheet identik di kedua halaman karena keduanya memakai bundle SPA yang sama; yang membedakan kecepatan tampilnya adalah konten dan data yang dirender setelah bundle berjalan, terlihat dari Speed Index dashboard yang lebih lambat.')
H('Detailed File Request Analysis',2)
P('Dokumen HTML awal hanya sekitar 3 KB, lalu browser mengunduh 2 file script (total 2,72 MB) dan 4 stylesheet (66 KB), termasuk Tailwind dari CDN. Setelah bundle berjalan, aplikasi merender halaman login atau dashboard dan memanggil API lokal (mis. session/data Member) ke server Express di port 4829 yang terhubung ke MySQL lokal. Respons server awal sangat cepat (audit server-response-time: root document 0–20 ms), jadi bottleneck bukan di server/database lokal, melainkan di ukuran dan pemrosesan bundle JavaScript di browser. TBT 0 ms menunjukkan bundle tersebut tidak menimbulkan long task yang memblokir main thread pada mode Desktop, tetapi ukuran 2,72 MB tetap menjadi risiko utama pada jaringan dan perangkat yang lebih lemah di production.')
H('Improvement Recommendations',2)
P('Opportunities/diagnostics teratas dari Lighthouse (konsisten di semua run):')
table(['Rekomendasi Lighthouse','Estimasi penghematan','Analisis'],[
 ['Reduce unused JavaScript','±2.399–2.422 KiB','Prioritas utama: sebagian besar bundle 2,72 MB tidak terpakai di halaman yang diuji. Terapkan code splitting/lazy loading per route (login tidak perlu memuat kode dashboard/admin, dan sebaliknya).'],
 ['Reduce unused CSS','38 KiB (dashboard) – 53 KiB (login)','Bersihkan CSS tak terpakai; build Tailwind lokal akan memangkasnya otomatis (purge) dibanding CDN runtime.'],
 ['Minify JavaScript','17 KiB','Pastikan bundle production ter-minify penuh.'],
 ['Minify CSS','16 KiB','Minify stylesheet hasil build.'],
 ['Network dependency tree (diagnostic)','—','Rantai dependensi jaringan perlu dipendekkan: hindari pemuatan berantai dari CDN pihak ketiga (Tailwind) sebelum render.'],
])
P('Rekomendasi tindak lanjut: (1) build Tailwind CSS secara lokal saat deployment, menggantikan CDN runtime — menghilangkan ketergantungan pihak ketiga, redirect, dan kompilasi di browser yang memperlambat cold start; (2) code splitting bundle SPA per halaman/role; (3) aktifkan kompresi gzip/brotli dan header cache untuk aset statis di production (temuan F pada Pingdom sebelumnya), karena di lokal kompresi tidak terasa tetapi di internet bundle 2,72 MB tanpa kompresi adalah beban terbesar; (4) pertahankan CLS yang sudah nyaris nol dengan memberi dimensi tetap pada gambar/elemen dinamis.')
img(f'{EV}/crop-lighthouse-login-run1-score.jpg','Gambar 1. Lighthouse halaman login Member run 1 — Performance 100 (Desktop).',width=3.4)
img(f'{EV}/crop-lighthouse-dashboard-run2-score.jpg','Gambar 2. Lighthouse dashboard Member run 2 (median) — Performance 98 (Desktop).',width=3.4)
img(f'{EV}/crop-lighthouse-dashboard-run1-score.jpg','Gambar 3. Lighthouse dashboard Member run 1 (cold start) — Performance 71, FCP/LCP 2,6 detik.',width=3.4)
img(f'{EV}/crop-lighthouse-dashboard-run1-metrics.jpg','Gambar 4. Metrik dashboard run 1: FCP 2,6 detik dan LCP 2,6 detik.',width=3.4)
H('Findings Analysis and Conclusion')
bullets([
 'AppCenter lokal berkinerja sangat baik pada mode Desktop: skor median login 100 dan dashboard 98, FCP/LCP median di bawah 0,6 detik, TBT 0 ms, CLS 0 (login) dan 0,004 (dashboard).',
 'Run pertama dashboard (71; FCP/LCP/Speed Index 2,6 detik) menunjukkan efek cold start; run 2–3 stabil di 98–99. Median 3 run dipakai sebagai hasil utama dan seluruh run dilaporkan transparan.',
 'Bottleneck utama sama dengan versi production: bundle JavaScript SPA ±2,72 MB (92–97% byte weight), dengan unused JavaScript ±2,4 MB menurut Lighthouse. Jumlah request yang sedikit (12–16) dan respons server lokal yang sangat cepat (0–20 ms) membuat skor lokal tetap tinggi.',
 'Speed Index dashboard (median 1,54 detik) lebih lambat dari login (0,69 detik) karena konten dashboard terisi bertahap, walaupun FCP/LCP keduanya sama-sama cepat.',
 'Kesimpulan: secara lokal performa AppCenter excellent, tetapi angka ini terbantu ketiadaan latensi internet. Perbaikan berdampak terbesar untuk production adalah code splitting/lazy loading, build Tailwind lokal menggantikan CDN, minify, serta gzip/brotli dan header cache.',
])
H('Appendices (Optional)')
P('Link dokumentasi proyek: https://github.com/fiko942/appcenter-pkpl. URL lokal yang diuji: http://localhost:4829/#/member/login dan http://localhost:4829/#/member/dashboard (setelah login akun Member demo lokal). Lingkungan: Chrome DevTools Lighthouse 13.6.0, kategori Performance, Navigation mode, Desktop (simulasi throttling RTT 40 ms, throughput 10.240 Kbps, CPU multiplier 1), 16 Desember 2026 sekitar 22.26–22.33 WIB, 3 run per halaman. Database: MySQL 8.4.7 lokal via DBngin, database appcenter_pkpl (40 tabel dari skema Prisma + seed demo: 1 Member, 1 admin, 3 produk), karena database online proyek sedang down sehingga data production tidak dapat dimigrasi. Screenshot hasil Lighthouse terlampir sebagai Gambar 1–4; laporan JSON Lighthouse per run disimpan sebagai bukti angka (lighthouse-login-run1..3.json dan lighthouse-dashboard-run1..3.json). Batasan: hasil lokal cenderung lebih tinggi daripada production karena tanpa latensi internet; data yang dipakai adalah seed demo, bukan data production; pengujian hanya kategori Performance mode Desktop pada dua halaman Member.')
img(f'{EV}/landing-local.jpg','Gambar 5. Halaman awal AppCenter lokal di http://localhost:4829/.')
img(f'{EV}/login-local.jpg','Gambar 6. Halaman login Member lokal.')
img(f'{EV}/dashboard-local.jpg','Gambar 7. Dashboard Member lokal setelah login akun demo (Member Demo).')
out=f'{BASE}/final/Lab-Session_Modul-6_Lighthouse-Lokal_AppCenter.docx'
d.save(out); print(out,os.path.getsize(out))

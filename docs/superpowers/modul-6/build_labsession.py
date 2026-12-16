import docx, os
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from PIL import Image
BASE='/home/hatch/workspace/pkpl-modul6'; EV=f'{BASE}/evidence'
def crop(src,dst,box):
    im=Image.open(src); w,h=im.size
    im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))).save(dst)
crop(f'{EV}/appcenter2-2.png',f'{EV}/crop-appcenter-summary.png',(0.06,0.255,0.94,0.665))
crop(f'{EV}/appcenter1-3.png',f'{EV}/crop-appcenter-breakdown.png',(0.06,0.02,0.94,0.905))
crop(f'{EV}/appcenter1-4.png',f'{EV}/crop-appcenter-domain.png',(0.06,0.02,0.94,0.60))
d=docx.Document(f'{BASE}/Non-Functional_Web_Testing_Template.docx')
body=d.element.body
for el in list(body)[31:-1]: body.remove(el)
d.paragraphs[14].text='Lab Session Modul 6: AppCenter Ziqva Labs (Production)'
tbl=d.tables[0]
for line in ['Wiji Fiko Teren','NIM 202310370311437','Informatika AD / PKPL D — Universitas Muhammadiyah Malang','']:
    p=OxmlElement('w:p'); tbl._tbl.addprevious(p); par=Paragraph(p,d)
    par.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=par.add_run(line); r.font.size=Pt(12)
tblPr=tbl._tbl.tblPr
for e in tblPr.findall(qn('w:tblpPr')): tblPr.remove(e)
tbl.rows[1].cells[0].text='1'; tbl.rows[1].cells[1].text='Wiji Fiko Teren (202310370311437)'
tbl.rows[1].cells[2].text='Lab Session Modul 6: performance testing Pingdom pada proyek web sendiri yang sudah hosted (AppCenter production), dokumentasi template resmi.'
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
def img(path,caption):
    p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path,width=Inches(5.6))
    c=d.add_paragraph(); c.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=c.add_run(caption); r.italic=True; r.font.size=Pt(9)
_pb=d.add_paragraph(); _pb.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
H('GENERAL INFORMATION')
table(['Item','Keterangan'],[
 ['Nama penguji','Wiji Fiko Teren'],
 ['NIM / Kelas','202310370311437 (ganjil) / Informatika AD — PKPL D'],
 ['Nama proyek','AppCenter Ziqva Labs — marketplace/store lisensi & download software (scope pengujian PKPL: Member)'],
 ['URL proyek (production, hosted)','https://appcenter.ziqva.com/'],
 ['Link dokumentasi proyek','https://github.com/fiko942/appcenter-pkpl (repo dokumentasi & pengujian PKPL AppCenter)'],
 ['Jenis pengujian','Performance testing (page speed) proyek web sendiri — Lab Session Modul 6'],
 ['Tool','Pingdom Website Speed Test (https://tools.pingdom.com/) — dipilih karena website sudah hosted/production, sesuai ketentuan Modul 6 hlm. 19'],
 ['Lokasi pengujian (Test from)','Asia - Japan - Tokyo (sama dengan lokasi pre-lab agar dapat dibandingkan)'],
 ['Tanggal pengujian','16 Desember 2026, sekitar 21.46–21.48 WIB (dua run)'],
])
P('Sesuai ketentuan Modul 6 untuk Lab Session, proyek web yang sudah hosted diuji dengan Pingdom, sedangkan Lighthouse dipakai bila proyek masih berjalan lokal. AppCenter sudah berjalan di production (appcenter.ziqva.com), sehingga tool yang digunakan adalah Pingdom. Pengujian dilakukan dua kali dari lokasi yang sama untuk memastikan konsistensi: run pertama load time 1,17 detik dan run kedua 955 ms, dengan grade, page size, dan jumlah request yang identik. Nilai run kedua dipakai sebagai hasil utama dan run pertama dicatat sebagai bukti konsistensi. Pingdom menguji halaman publik (landing) tanpa login, sehingga dashboard Member setelah login tidak tercakup; batasan ini dinyatakan apa adanya.')
H('TESTING SUMMARY')
table(['Metrik','Run 1','Run 2 (hasil utama)'],[
 ['Performance Grade','B (87)','B (87)'],
 ['Page Load Time','1,17 detik','955 ms'],
 ['Page Size','3,1 MB','3,1 MB'],
 ['Number of Requests','9','9'],
 ['Response codes','200 OK: 8, 302 Found: 1','(breakdown sama dengan run 1)'],
 ['Link hasil Pingdom','tools.pingdom.com/#689fd44920400000','tools.pingdom.com/#689fd4e977400000'],
])
P('AppCenter production memperoleh grade B (87) dengan load time di bawah 1,2 detik pada kedua run, walaupun page size-nya 3,1 MB. Kunci kecepatannya adalah jumlah request yang sangat sedikit, hanya 9 request — jauh lebih sedikit dibanding website I-Lab (35 request) dan Informatika UMM (158 request) pada pre-lab. Ini membuktikan temuan pre-lab: jumlah request dan overhead per request berpengaruh lebih besar terhadap load time daripada ukuran halaman semata.')
H('TESTING DETAILS')
H('Page Size and Elements',2)
P('Total Page Size: 3,1 MB. Distribusi ukuran elemen:')
table(['Content Type','Ukuran','Persentase'],[
 ['Script (JavaScript)','3,0 MB','97,62%'],['CSS','68,6 KB','2,23%'],['HTML','2,2 KB','0,07%'],
 ['Error','1,9 KB','0,06%'],['Redirect','653,0 B','0,02%'],['Total','3,1 MB','100,00%'],
])
P('Hampir seluruh ukuran halaman (97,62% atau 3,0 MB) adalah JavaScript. Ini pola khas Single Page Application (SPA): HTML awal hanya 2,2 KB sebagai shell, lalu satu bundle JavaScript besar dimuat untuk menjalankan seluruh aplikasi di browser. Konsekuensinya, bottleneck utama AppCenter adalah ukuran bundle JavaScript — apalagi kompresi gzip belum aktif (rekomendasi "Compress components with gzip" bernilai F), sehingga 3,0 MB JavaScript dikirim tanpa kompresi. Dengan gzip/brotli, ukuran transfer bundle teks seperti ini umumnya dapat dipangkas sangat signifikan.')
H('Number of Requests',2)
P('Total Requests: 9. Distribusi request per content type dan per domain:')
table(['Content Type','Request','Persentase'],[
 ['CSS','4','44,44%'],['Script','2','22,22%'],['HTML','1','11,11%'],['Error','1','11,11%'],['Redirect','1','11,11%'],['Total','9','100,00%'],
])
table(['Domain','Ukuran','Request'],[
 ['appcenter.ziqva.com','2,9 MB (95,83%)','6 (66,67%)'],
 ['cdn.tailwindcss.com','126,9 KB (4,13%)','2 (22,22%)'],
 ['fonts.googleapis.com','1,3 KB (0,04%)','1 (11,11%)'],
 ['Total','3,1 MB','9'],
])
P('Hanya ada tiga domain yang terlibat dan 95,83% ukuran berasal dari domain sendiri, sehingga DNS lookup minimal (rekomendasi "Reduce DNS lookups" bernilai A). Dua request ke cdn.tailwindcss.com (126,9 KB) menunjukkan Tailwind CSS masih dimuat dari CDN runtime, termasuk satu redirect 302 dari cdn.tailwindcss.com (653,0 B) — inilah satu-satunya redirect pada pengujian ini (response code 200 OK: 8, 302 Found: 1). Satu request berkategori Error (1,9 KB) menunjukkan ada aset kecil yang gagal dimuat sebagaimana mestinya, namun tidak mengganggu pemuatan halaman utama.')
H('Detailed File Request Analysis',2)
P('File pertama adalah dokumen HTML https://appcenter.ziqva.com/ sebesar 2,2 KB, diikuti request ke cdn.tailwindcss.com yang mengalami redirect 302 (653,0 B), lalu bundle JavaScript aplikasi dari domain sendiri yang mendominasi total 3,1 MB. Dengan hanya 9 request dalam satu halaman daftar file Pingdom, struktur pemuatan AppCenter sangat ramping dibanding website konten pada pre-lab. Risiko performanya terkonsentrasi pada satu titik: bundle JavaScript 3,0 MB tanpa kompresi. Pada koneksi lambat atau perangkat kelas bawah, bundle sebesar ini tetap berpotensi memperlambat waktu interaktif (parsing dan eksekusi JavaScript), walaupun load time terukur dari Tokyo cepat karena request-nya sedikit dan server merespons baik.')
H('Improvement Recommendations',2)
table(['Grade','Rekomendasi Pingdom','Analisis'],[
 ['F','Compress components with gzip','Prioritas utama: aktifkan gzip/brotli di server (Nginx) untuk JS/CSS/HTML. Bundle JS 3,0 MB adalah kandidat penghematan terbesar.'],
 ['F','Add Expires headers','Tambahkan header cache (Expires/Cache-Control) untuk aset statis ber-hash agar kunjungan berulang tidak mengunduh ulang bundle.'],
 ['B','Avoid URL redirects','Satu redirect 302 dari cdn.tailwindcss.com; hilang bila Tailwind di-build lokal, bukan CDN runtime.'],
 ['A','Make fewer HTTP requests','Sudah sangat baik: hanya 9 request.'],
 ['A','Use cookie-free domains','Tidak ada beban cookie pada aset statis.'],
 ['A','Put CSS at top','CSS sudah ditempatkan dengan benar.'],
 ['A','Reduce DNS lookups','Hanya tiga domain, lookup minimal.'],
])
P('Rekomendasi tindak lanjut di luar daftar Pingdom: (1) code splitting/lazy loading agar bundle 3,0 MB tidak dimuat seluruhnya di halaman awal; (2) build Tailwind CSS secara lokal saat deployment menggantikan CDN runtime, sekaligus menghilangkan redirect dan ketergantungan pihak ketiga; (3) periksa satu request Error 1,9 KB agar tidak ada aset gagal muat.')
img(f'{EV}/crop-appcenter-summary.png','Gambar 1. Ringkasan hasil Pingdom AppCenter production run utama (grade B 87, 3,1 MB, 955 ms, 9 request).')
img(f'{EV}/crop-appcenter-breakdown.png','Gambar 2. Breakdown response codes, ukuran konten, dan request AppCenter.')
img(f'{EV}/crop-appcenter-domain.png','Gambar 3. Distribusi ukuran dan request per domain AppCenter.')
H('Findings Analysis and Conclusion')
bullets([
 'AppCenter production berkinerja baik: grade B (87), load time 955 ms (run pembanding 1,17 detik), page size 3,1 MB, hanya 9 request.',
 'Kekuatan utamanya adalah request yang sangat sedikit dan dominasi satu domain (95,83%), sehingga overhead koneksi dan DNS minimal.',
 'Bottleneck utamanya adalah bundle JavaScript SPA sebesar 3,0 MB (97,62% ukuran halaman) yang dikirim tanpa kompresi gzip (F) dan tanpa header cache yang memadai (Expires headers F).',
 'Ketergantungan kecil pada cdn.tailwindcss.com (126,9 KB, 2 request, 1 redirect 302) sebaiknya diganti build Tailwind lokal.',
 'Dibanding pre-lab, AppCenter adalah yang tercepat (955 ms) walaupun ukurannya di tengah (3,1 MB, di antara I-Lab 2,6 MB dan Informatika 4,1 MB) — konsisten dengan kesimpulan pre-lab bahwa jumlah request lebih menentukan load time daripada ukuran halaman.',
 'Kesimpulan: performa halaman publik AppCenter sudah acceptable, dan perbaikan berdampak terbesar berikutnya adalah mengaktifkan gzip/brotli serta header cache, disusul code splitting bundle JavaScript.',
])
H('Appendices (Optional)')
P('Link hasil pengujian Pingdom: run utama https://tools.pingdom.com/#689fd4e977400000 (955 ms); run pembanding https://tools.pingdom.com/#689fd44920400000 (1,17 detik). Link dokumentasi proyek: https://github.com/fiko942/appcenter-pkpl. Screenshot ringkasan dan breakdown terlampir sebagai Gambar 1–3. Batasan pengujian: Pingdom hanya menguji halaman publik tanpa login dari server Tokyo pada satu waktu; hasil absolut dapat berubah mengikuti kondisi jaringan, dan halaman Member setelah login tidak tercakup.')
out=f'{BASE}/final/Lab-Session_Modul-6_Pingdom_AppCenter.docx'
d.save(out); print(out,os.path.getsize(out))

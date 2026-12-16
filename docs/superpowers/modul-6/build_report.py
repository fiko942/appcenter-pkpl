import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image
import os

BASE='/home/hatch/workspace/pkpl-modul6'
EV=os.path.join(BASE,'evidence')
# crop evidence (remove black overlay bottom-left + irrelevant top)
def crop(src,dst,box):
    im=Image.open(src); w,h=im.size
    im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))).save(dst)
crop(f'{EV}/ilab-2.png',f'{EV}/crop-ilab-summary.png',(0.06,0.255,0.94,0.665))
crop(f'{EV}/ilab-3.png',f'{EV}/crop-ilab-breakdown.png',(0.06,0.02,0.94,0.905))
crop(f'{EV}/informatika-2.png',f'{EV}/crop-info-summary.png',(0.06,0.255,0.94,0.665))
crop(f'{EV}/informatika-3.png',f'{EV}/crop-info-breakdown.png',(0.06,0.02,0.94,0.905))
crop(f'{EV}/informatika-4.png',f'{EV}/crop-info-domain.png',(0.06,0.02,0.94,0.905))

d=docx.Document(f'{BASE}/Non-Functional_Web_Testing_Template.docx')
body=d.element.body
# keep cover (0..29) + version table (30); delete rest except sectPr
for el in list(body)[31:-1]: body.remove(el)
d.paragraphs[14].text='Pre-Lab Modul 6: Website I-Lab dan Informatika UMM'
# identity lines inserted before version table
tbl=d.tables[0]
for line in ['Wiji Fiko Teren','NIM 202310370311437','Informatika AD / PKPL D — Universitas Muhammadiyah Malang','']:
    p=OxmlElement('w:p'); tbl._tbl.addprevious(p)
    from docx.text.paragraph import Paragraph
    par=Paragraph(p,d); par.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=par.add_run(line); r.font.size=Pt(12)
# un-float version table (template anchors it, causing overlap)
tblPr=tbl._tbl.tblPr
for tag in ['w:tblpPr']:
    for e in tblPr.findall(qn(tag)): tblPr.remove(e)
tbl.rows[1].cells[0].text='1'
tbl.rows[1].cells[1].text='Wiji Fiko Teren (202310370311437)'
tbl.rows[1].cells[2].text='Pre-lab Modul 6 (NIM ganjil): performance testing Pingdom pada website I-Lab dan Informatika UMM, analisis, dan perbandingan.'

def shade(cell,color='D9E2F3'):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd')
    sh.set(qn('w:fill'),color); tcPr.append(sh)
def H(text,level=1):
    p=d.add_heading(text,level=level); return p
def P(text,bold_prefix=None):
    p=d.add_paragraph()
    if bold_prefix:
        r=p.add_run(bold_prefix); r.bold=True
    p.add_run(text); return p
def bullets(items):
    for it in items:
        par=d.add_paragraph(); par.paragraph_format.left_indent=Inches(0.25); par.add_run('•  '+it)
def table(headers,rows,widths=None):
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
 ['Mata kuliah','Pengujian dan Penjaminan Kualitas Perangkat Lunak (PKPL) — Modul 6: Non-Functional Testing'],
 ['Jenis pengujian','Performance testing (page speed) untuk proyek berbasis web'],
 ['Tool','Pingdom Website Speed Test (https://tools.pingdom.com/)'],
 ['Lokasi pengujian (Test from)','Asia - Japan - Tokyo (sama untuk kedua website agar perbandingan adil)'],
 ['Tanggal pengujian','16 Desember 2026, sekitar 21.31–21.37 WIB'],
 ['Website 1','I-Lab UMM — https://i-lab.umm.ac.id/'],
 ['Website 2','Informatika UMM — https://informatika.umm.ac.id/'],
])
P('Sesuai ketentuan Modul 6 untuk proyek web dengan NIM ganjil, pre-lab dilakukan dengan Pingdom pada website I-Lab dan website Informatika UMM. Kedua website diuji dari lokasi server pengujian yang sama (Asia - Japan - Tokyo) pada malam yang sama, sehingga perbedaan hasil terutama mencerminkan perbedaan halaman itu sendiri, bukan perbedaan lokasi atau waktu pengujian. Website I-Lab diuji dua kali untuk memastikan konsistensi: run pertama load time 1,46 detik dan run kedua 1,36 detik, dengan grade, page size, jumlah request, dan seluruh breakdown yang identik. Nilai yang dipakai sebagai hasil utama I-Lab adalah run kedua (1,36 detik), dan run pertama dicatat sebagai bukti konsistensi.')

H('TESTING SUMMARY')
table(['Metrik','I-Lab UMM','Informatika UMM','Selisih'],[
 ['Performance Grade','B (86)','D (68)','I-Lab lebih tinggi 18 poin'],
 ['Page Load Time','1,36 detik','3,31 detik','Informatika 1,95 detik lebih lambat (±2,4×)'],
 ['Page Size','2,6 MB','4,1 MB','Informatika ±58% lebih besar'],
 ['Number of Requests','35','158','Informatika ±4,5× lebih banyak'],
 ['Response codes','200 OK: 35','200: 151, 204: 4, 302: 3','Informatika memiliki redirect'],
 ['Link hasil Pingdom','tools.pingdom.com/#689fd23dc0800000','tools.pingdom.com/#689fd1c250800000','—'],
])
P('Secara ringkas, website I-Lab tampil jauh lebih efisien: grade B (86), selesai dimuat dalam 1,36 detik dengan 35 request, sedangkan website Informatika memperoleh grade D (68), membutuhkan 3,31 detik dan 158 request. Perbedaan terbesar bukan pada ukuran halaman semata (2,6 MB vs 4,1 MB), melainkan pada jumlah request yang 4,5 kali lipat lebih banyak di website Informatika.')

H('TESTING DETAILS — Website I-Lab UMM')
H('Page Size and Elements',2)
P('Total Page Size: 2,6 MB. Distribusi ukuran elemen:')
table(['Content Type','Ukuran','Persentase'],[
 ['Image','2,1 MB','78,55%'],['Script (JavaScript)','458,8 KB','17,45%'],['Font','54,9 KB','2,09%'],
 ['Error','29,3 KB','1,11%'],['CSS','12,4 KB','0,47%'],['HTML','8,6 KB','0,33%'],['Total','2,6 MB','100,00%'],
])
P('Gambar mendominasi ukuran halaman I-Lab (78,55% atau 2,1 MB dari 2,6 MB). Artinya, bottleneck utama I-Lab adalah aset gambar, bukan kode: HTML hanya 8,6 KB dan CSS hanya 12,4 KB, yang menunjukkan struktur halaman yang ramping (halaman berbasis Next.js, terlihat dari path /_next/static/ pada daftar file request). JavaScript sebesar 458,8 KB masih wajar untuk aplikasi web modern.')
H('Number of Requests',2)
P('Total Requests: 35, seluruhnya dari satu domain (i-lab.umm.ac.id, 100%) dan seluruhnya berstatus 200 OK. Distribusi request:')
table(['Content Type','Request','Persentase'],[
 ['Image','15','42,86%'],['Script','13','37,14%'],['Font','3','8,57%'],['Error','2','5,71%'],
 ['HTML','1','2,86%'],['CSS','1','2,86%'],['Total','35','100,00%'],
])
P('Tidak ada request ke domain pihak ketiga sama sekali, sehingga tidak ada biaya DNS lookup dan koneksi tambahan ke server luar. Ini salah satu alasan load time I-Lab tetap cepat walaupun ukuran halamannya 2,6 MB.')
H('Detailed File Request Analysis',2)
P('File pertama yang dimuat adalah dokumen HTML https://i-lab.umm.ac.id/ sebesar 8,6 KB, diikuti font dari /_next/static/media/ (27,5 KB, 19,1 KB, 8,3 KB), satu file CSS 12,4 KB, dan chunk JavaScript Next.js (antara lain main 38,2 KB dan framework 46,1 KB; pada run kedua terlihat chunk halaman sebesar 332,5 KB). Pola ini khas aplikasi Next.js dengan code splitting: JavaScript dipecah menjadi beberapa chunk yang dimuat sesuai kebutuhan halaman. Kategori "Error" sebesar 29,3 KB (2 request) menunjukkan ada aset yang gagal dimuat sebagaimana mestinya, namun seluruh response code tercatat 200 OK sehingga tidak ada request yang benar-benar gagal di level HTTP.')
H('Improvement Recommendations (I-Lab)',2)
table(['Grade','Rekomendasi Pingdom','Analisis'],[
 ['F (45)','Add Expires headers','Kelemahan utama I-Lab: aset statis belum memiliki header cache (Expires/Cache-Control) yang memadai, sehingga browser pengunjung berulang harus mengunduh ulang aset yang sama.'],
 ['E (60)','Make fewer HTTP requests','35 request dinilai masih bisa dikurangi, terutama 15 request gambar dan 13 request script.'],
 ['A (100)','Compress components with gzip','Kompresi sudah aktif dan optimal.'],
 ['A (100)','Use cookie-free domains','Tidak ada beban cookie pada aset statis.'],
 ['A (100)','Put CSS at top','CSS sudah ditempatkan dengan benar di awal dokumen.'],
 ['A (100)','Reduce DNS lookups','Hanya satu domain, tidak ada lookup tambahan.'],
 ['A (100)','Remove duplicate JavaScript and CSS','Tidak ada file JS/CSS duplikat.'],
])
img(f'{EV}/crop-ilab-summary.png','Gambar 1. Ringkasan hasil Pingdom website I-Lab (grade B 86, 2,6 MB, 1,36 detik, 35 request).')
img(f'{EV}/crop-ilab-breakdown.png','Gambar 2. Breakdown response codes, ukuran konten, dan request website I-Lab.')

H('TESTING DETAILS — Website Informatika UMM')
H('Page Size and Elements',2)
P('Total Page Size: 4,1 MB pada ringkasan Pingdom (total breakdown per content type tercatat 4,0 MB; selisih kecil ini berasal dari pembulatan/pengelompokan Pingdom sendiri). Distribusi ukuran elemen:')
table(['Content Type','Ukuran','Persentase'],[
 ['Script (JavaScript)','1,8 MB','43,46%'],['Image','891,5 KB','22,10%'],['Font','887,8 KB','22,01%'],
 ['CSS','326,2 KB','8,09%'],['HTML','104,0 KB','2,58%'],['Error','65,5 KB','1,62%'],['Other','5,7 KB','0,14%'],['Total','4,0 MB','100,00%'],
])
P('Berbeda dengan I-Lab, beban terbesar website Informatika adalah JavaScript (1,8 MB, 43,46%), disusul gambar (891,5 KB) dan font (887,8 KB) yang hampir sama besar. Font sebesar 887,8 KB tergolong sangat besar untuk satu halaman dan menunjukkan banyak varian/weight font yang dimuat. HTML sebesar 104,0 KB juga jauh lebih besar dari I-Lab (8,6 KB), konsisten dengan halaman WordPress yang kaya konten dan plugin (path /wp-content/plugins/ dan /wp-content/themes/ terlihat pada daftar file request).')
H('Number of Requests',2)
P('Total Requests: 158 pada ringkasan Pingdom (breakdown per content type berjumlah 154; 4 request sisanya tidak terkelompokkan per content type oleh Pingdom). Distribusi request per content type:')
table(['Content Type','Request','Persentase'],[
 ['Script','59','38,31%'],['CSS','53','34,42%'],['Font','15','9,74%'],['Image','15','9,74%'],
 ['XHR','6','3,90%'],['Other','4','2,60%'],['HTML','2','1,30%'],['Total','154','100,00%'],
])
P('Sebanyak 112 dari 154 request terkelompok adalah file Script (59) dan CSS (53). Ini pola khas website WordPress dengan banyak plugin: setiap plugin menyuntikkan file JS dan CSS-nya sendiri, sehingga browser harus melakukan sangat banyak request kecil sebelum halaman selesai dimuat. Response code-nya: 200 OK sebanyak 151, 204 No Content sebanyak 4, dan 302 Found (redirect) sebanyak 3.')
P('Dari sisi domain, 130 request (82,28%) berasal dari informatika.umm.ac.id sendiri sebesar 2,6 MB (67,06%), sedangkan sisanya berasal dari pihak ketiga: www.youtube.com 13 request sebesar 976,9 KB (24,73% ukuran halaman — embed video YouTube), fonts.gstatic.com 5 request, googleads.g.doubleclick.net 3 request, jnn-pa.googleapis.com 2 request, fonts.googleapis.com 1 request, dan domain lain 4 request. Google Tag Manager menyumbang 185,7 KB. Jadi hampir seperempat ukuran halaman Informatika berasal dari embed YouTube, bukan konten utamanya sendiri.')
H('Detailed File Request Analysis',2)
P('Dokumen HTML utama https://informatika.umm.ac.id/ berukuran 30,7 KB, diikuti deretan file CSS dari /wp-content/plugins/ dan /wp-content/themes/ (13,6 KB, 4,8 KB, 1,1 KB, 2,0 KB, 5,8 KB, 2,5 KB, 23,3 KB, dan seterusnya hingga total 158 request dalam 16 halaman daftar file Pingdom). Banyaknya file CSS/JS berukuran kecil dari plugin yang berbeda-beda adalah penyebab utama rekomendasi "Make fewer HTTP requests" bernilai F: overhead per request (DNS, koneksi, header) menjadi dominan. Tiga response 302 menunjukkan adanya redirect yang menambah waktu tunggu, sesuai rekomendasi "Avoid URL redirects" bernilai C.')
H('Improvement Recommendations (Informatika)',2)
table(['Grade','Rekomendasi Pingdom','Analisis'],[
 ['F','Compress components with gzip','Kompresi gzip belum diterapkan secara memadai; dengan JS 1,8 MB dan CSS 326,2 KB, kompresi berpotensi memangkas ukuran transfer secara signifikan.'],
 ['F','Add Expires headers','Aset statis belum memanfaatkan browser caching, sehingga kunjungan berulang tetap mengunduh ulang banyak file.'],
 ['F','Make fewer HTTP requests','158 request adalah masalah terbesar; perlu penggabungan (bundling/minify) JS/CSS plugin dan pengurangan plugin yang tidak perlu.'],
 ['D','Use cookie-free domains','Aset statis masih membawa cookie sehingga ukuran request membengkak.'],
 ['D','Reduce DNS lookups','Banyak domain pihak ketiga (YouTube, Google Fonts, Tag Manager, DoubleClick, Cloudflare Insights) menambah lookup DNS.'],
 ['C','Avoid URL redirects','Terdapat 3 redirect 302 yang menambah latensi.'],
 ['A','Put CSS at top','Satu-satunya aspek yang sudah optimal: CSS ditempatkan di awal dokumen.'],
])
img(f'{EV}/crop-info-summary.png','Gambar 3. Ringkasan hasil Pingdom website Informatika UMM (grade D 68, 4,1 MB, 3,31 detik, 158 request).')
img(f'{EV}/crop-info-breakdown.png','Gambar 4. Breakdown response codes, ukuran konten, dan request website Informatika UMM.')
img(f'{EV}/crop-info-domain.png','Gambar 5. Distribusi ukuran dan request per domain website Informatika UMM.')

H('PERBANDINGAN DAN ANALISIS')
table(['Aspek','I-Lab UMM','Informatika UMM','Interpretasi'],[
 ['Karakter halaman','Aplikasi web (Next.js), satu domain','Website konten WordPress + banyak plugin dan embed pihak ketiga','Perbedaan arsitektur menjelaskan sebagian besar selisih performa'],
 ['Bottleneck ukuran','Gambar 2,1 MB (78,55%)','JavaScript 1,8 MB (43,46%) + embed YouTube 976,9 KB','I-Lab berat di gambar; Informatika berat di kode dan embed'],
 ['Jumlah request','35','158','Request Informatika 4,5× lipat, overhead koneksi jauh lebih besar'],
 ['Domain pihak ketiga','Tidak ada (100% satu domain)','YouTube, Google Fonts, Tag Manager, DoubleClick, dll.','Informatika menanggung DNS lookup dan latensi pihak ketiga'],
 ['Kompresi gzip','A (100) — sudah aktif','F — belum memadai','Informatika kehilangan penghematan transfer terbesar'],
 ['Browser caching','F (45) — lemah','F — lemah','Keduanya sama-sama belum memanfaatkan cache browser'],
 ['Redirect','Tidak ada (semua 200)','3× 302','Redirect menambah waktu tunggu Informatika'],
 ['Load time','1,36 detik','3,31 detik','Hasil akhir: I-Lab ±2,4× lebih cepat'],
])
P('Perbandingan ini menunjukkan bahwa load time tidak ditentukan oleh ukuran halaman saja. Website Informatika hanya ±58% lebih besar dari I-Lab (4,1 MB vs 2,6 MB), tetapi membutuhkan waktu ±2,4 kali lebih lama (3,31 vs 1,36 detik). Penyebabnya adalah kombinasi tiga faktor: (1) jumlah request 158 vs 35, sehingga overhead per request menumpuk; (2) kompresi gzip yang belum memadai di Informatika, padahal I-Lab sudah optimal (A 100); dan (3) ketergantungan pada domain pihak ketiga, terutama embed YouTube yang menyumbang 976,9 KB (24,73%) dan 13 request. Sebaliknya, I-Lab efisien karena seluruh aset berasal dari satu domain, CSS hanya satu file 12,4 KB, dan JavaScript ter-bundle rapi oleh Next.js — kelemahannya tinggal ukuran gambar (2,1 MB) dan header cache yang belum diatur (F 45).')
P('Perlu dicatat bahwa kedua website melayani fungsi yang berbeda: I-Lab adalah aplikasi layanan laboratorium dengan halaman yang fokus, sedangkan website Informatika adalah portal informasi program studi yang kaya konten, plugin, dan media. Karena itu perbandingan ini dibaca sebagai perbandingan performa halaman apa adanya dari lokasi dan waktu pengujian yang sama, bukan penilaian kualitas keseluruhan kedua website. Hasil Pingdom juga merupakan potret sesaat dari server Tokyo; nilai absolutnya dapat berubah mengikuti kondisi jaringan, tetapi urutan dan pola bottleneck-nya konsisten — terbukti dari dua run I-Lab yang menghasilkan grade, ukuran, dan breakdown identik dengan load time hanya berbeda 0,10 detik.')

H('Findings Analysis and Conclusion')
bullets([
 'Website I-Lab UMM berkinerja baik: grade B (86), load time 1,36 detik, page size 2,6 MB, 35 request, seluruhnya 200 OK dari satu domain.',
 'Bottleneck I-Lab adalah gambar (2,1 MB, 78,55% ukuran halaman) dan belum adanya Expires headers (F 45); kompresi gzip, cookie-free domain, posisi CSS, DNS, dan duplikasi JS/CSS sudah optimal (A 100).',
 'Website Informatika UMM berkinerja kurang: grade D (68), load time 3,31 detik, page size 4,1 MB, 158 request, dengan 3 redirect 302.',
 'Bottleneck Informatika adalah banyaknya request JS/CSS plugin WordPress (59 script + 53 CSS), JavaScript 1,8 MB tanpa kompresi memadai (gzip F), font 887,8 KB, dan embed YouTube 976,9 KB dari domain pihak ketiga.',
 'Kesimpulan: dari lokasi dan waktu pengujian yang sama, I-Lab ±2,4× lebih cepat dari Informatika terutama karena request yang jauh lebih sedikit, satu domain, dan kompresi yang sudah aktif — bukan semata-mata karena ukuran halamannya lebih kecil.',
 'Rekomendasi prioritas: untuk I-Lab, kompres/resize gambar dan tambahkan header cache; untuk Informatika, aktifkan gzip, gabungkan dan minify JS/CSS plugin, tambahkan Expires headers, kurangi varian font, dan muat embed YouTube secara lazy-load.',
])

H('Appendices (Optional)')
P('Link hasil pengujian Pingdom: I-Lab run utama https://tools.pingdom.com/#689fd23dc0800000 (run pembanding https://tools.pingdom.com/#689fd11919400000, load time 1,46 detik); Informatika https://tools.pingdom.com/#689fd1c250800000. Screenshot ringkasan dan breakdown kedua website terlampir sebagai Gambar 1–5 pada dokumen ini. Daftar file request lengkap (35 request I-Lab dan 158 request Informatika) tersedia pada halaman hasil Pingdom melalui link tersebut.')

out=f'{BASE}/final/Pre-Lab_Modul-6_Pingdom_I-Lab-Informatika.docx'
os.makedirs(os.path.dirname(out),exist_ok=True)
d.save(out); print(out,os.path.getsize(out))

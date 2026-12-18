---
title: "Mistral 5 Nano Muat Satu GPU, Flashnya Kejar Model Raksasa"
seoTitle: "Mistral 5 Nano Muat Satu GPU, Flashnya Kejar Model Raksasa"
seoDescription: "Mistral 5 Nano dan Flash rilis sebagai preview open weight pada 17 Desember 2026. Nano muat satu GPU, Flash skornya 40,4, harga API mulai 0,105 dolar."
description: "Mistral 5 Nano dan Flash rilis sebagai preview open weight pada 17 Desember 2026. Nano muat satu GPU, Flash skornya 40,4, harga API mulai 0,105 dolar."
category: berita
tags: ["Mistral 5", "Mistral 5 Nano", "Mistral 5 Flash", "model open weight", "NVIDIA"]
author: xdirga
publishedAt: 2026-12-18T12:35:00+07:00
status: published
featured: false
trending: false
cover: /covers/mistral-5-nano-flash-open-weight-satu-gpu.jpg
coverAlt: "Ilustrasi dua keping GPU abstrak berukuran beda di atas papan sirkuit teal gelap dengan cahaya magenta dan cyan, tanpa teks dan tanpa karakter"
---

Angka yang paling gampang diingat dari rilis Mistral kemarin bukan ukuran modelnya. Angkanya adalah 0,105 dolar. Segitu harga satu juta token masukan Mistral 5 Nano di API resminya selama masa preview, dan model yang sama bobotnya juga bisa lo unduh sendiri. Kombinasi murah di API dan terbuka bobotnya itu yang bikin pengumuman 17 Desember 2026 ini layak dibaca pelan pelan.

Mistral menyebut keluarga barunya dengan julukan resmi NemoChonks. Isinya dua model, Mistral 5 Nano dan Mistral 5 Flash, dan keduanya masih berlabel preview. Mereka dilatih awal bareng NVIDIA lewat Nemotron Coalition di platform DSX AI Factory, lalu tahap latih lanjutannya dikerjakan Mistral. Jadi ini bukan model tempelan logo. Ini hasil kerja bareng dua tim pretraining yang namanya disebut terang terangan di pengumuman resmi.

## Nano Dulu, Karena Di Situlah Ceritanya

Kartu model resmi di Hugging Face mencatat Nano punya 95,2 miliar parameter total dengan 6,7 miliar yang aktif untuk tiap token. Angka blog resminya dibulatkan jadi 95 miliar dan 7 miliar aktif, jadi jangan kaget kalau lo menemukan dua versi angka yang sama sama resmi. Yang penting buat pemakaian nyata adalah kebutuhan mesinnya. Nano dirancang jalan di satu GPU H100 atau H200, menerima teks dan gambar lalu menjawab dalam teks, dengan jendela konteks satu juta token.

Satu GPU di sini tetap GPU kelas server ya, bukan kartu grafis gaming di PC rumahan. Bedanya dengan model raksasa lain adalah lo tidak perlu menyewa klaster berisi banyak GPU cuma buat menyalakan modelnya. Buat tim yang datanya tidak boleh keluar dari gedung sendiri, itu perbedaan antara rencana yang masuk akal dan rencana yang berhenti di proposal.

Nano juga punya tiga tingkat usaha penalaran yang bisa lo pilih per permintaan. Tingkat rendah buat tugas sederhana yang butuh cepat, tingkat tinggi sebagai bawaan buat kerja harian, dan tingkat maksimum buat soal berlapis yang rela lo tunggu lebih lama. Kartu modelnya menyebut dukungan sekitar 50 bahasa, tapi kualitas Bahasa Indonesianya tidak dirinci. Artikel ini tidak akan mengarang nilai buat hal yang belum mereka umumkan.

## Flash Buat Yang Butuh Otak Lebih Besar

Saudara besarnya, Mistral 5 Flash, membawa 422 miliar parameter dengan 24 miliar aktif. Dokumentasi resmi Mistral mencatat jendela konteks satu juta token dan keluaran maksimum 256 ribu token, plus dukungan pemanggilan fungsi dan keluaran terstruktur buat alur agen. Statusnya public preview, sama seperti Nano.

Di Artificial Analysis Intelligence Index, Flash mencetak skor 40,4 menurut pengumuman Mistral. Mistral juga mengklaim Nano dan Flash mengambil dua dari lima posisi teratas di antara model open weight pada indeks yang sama, dengan skor Nano 35,7 di kartu model resminya pada mode penalaran maksimum. Klaim peringkat itu datang dari Mistral yang mengutip indeks pihak luar, jadi bacanya tetap sebagai klaim vendor yang menunjuk papan skor publik, bukan hasil uji blog ini.

Ada satu angka internal yang menarik buat dibaca dengan kacamata yang sama. Mistral mengubah 200 pull request yang sudah tergabung di repositori mereka sendiri menjadi tugas coding yang bisa diverifikasi. Model mereka naik dari menyelesaikan 6 persen tugas pada era Devstral 2, ke 60 persen pada Mistral Large 4 bulan Oktober, lalu 77 persen memakai Flash. Mereka juga mengklaim Nano mengungguli Large 4 sambil berjalan lebih dari 15 kali lebih cepat. Uji di rumah sendiri memang tidak netral, tapi metodenya mereka ceritakan terbuka, dan itu lebih berguna daripada sekadar slogan.

## Tabelnya Biar Lo Tidak Bolak Balik

| Hal | Mistral 5 Nano | Mistral 5 Flash |
| --- | --- | --- |
| Parameter total dan aktif | 95,2 miliar dan 6,7 miliar | 422 miliar dan 24 miliar |
| Konteks | Satu juta token | Satu juta token |
| Masukan | Teks dan gambar | Teks dan gambar menurut pengumuman keluarga modelnya |
| Mesin buat jalan sendiri | Satu H100 atau H200 | Tidak dirinci di pengumuman resmi |
| Harga API per satu juta token masukan | 0,105 dolar | 0,21 dolar |
| Harga API per satu juta token keluaran | 0,30 dolar | 0,60 dolar |
| Status | Preview | Preview |

Harga masukan yang kena cache juga lebih murah lagi. Nano di 0,0125 dolar dan Flash di 0,025 dolar per satu juta token masukan tercache. Semua harga itu harga preview dari pengumuman resmi, jadi anggap saja bisa berubah waktu versi finalnya keluar.

## Hitungan Kasar Versi Gue

Biar angkanya terasa, gue hitung satu skenario sederhana dan asumsinya gue tulis terang. Misalkan lo menjalankan seribu tugas, tiap tugas membaca 20 ribu token dan menulis 5 ribu token, tanpa cache sama sekali. Nano akan menelan sekitar 3,6 dolar buat seribu tugas itu. Flash tepat dua kalinya, sekitar 7,2 dolar, karena semua tarifnya memang dua kali tarif Nano.

Itu bukan janji tagihan. Tugas agen nyata bisa membaca jauh lebih banyak token, apalagi kalau lo membiarkan modelnya menggali repositori besar berulang ulang. Tapi skenario kecil ini menunjukkan posisi harganya. Buat eksperimen dan beban kerja ringan, biaya API model sekelas ini sudah masuk wilayah uang jajan, dan keputusan lo bergeser dari sanggup bayar atau tidak menjadi perlu atau tidak.

Kalau lo lebih suka jalur tanpa API sama sekali, artikel [Ollama buat menjalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) membahas model kecil yang memang muat di perangkat rumahan. Nano berada beberapa tingkat di atas itu. Bobotnya terbuka, mesinnya tetap kelas server. Buat sekadar mencicipi model dari browser tanpa instalasi, [Hugging Face Spaces](/artikel/hugging-face-spaces-coba-ribuan-model-ai-gratis/) masih jadi pintu masuk paling gampang, walaupun ketersediaan demo klik langsung buat Nano tidak dijanjikan di pengumuman resminya.

## Lisensinya Terbuka Tapi Ada Pagarnya

Kedua model memakai lisensi Mistral Ecosystem Open Weight 5 yang digambarkan Mistral sebagai lisensi MIT termodifikasi. Ringkasan mereka sendiri bunyinya sederhana. Modelnya gratis dipakai kecuali lo menghasilkan banyak uang darinya, contoh yang mereka sebut adalah penyedia hosting model dan perusahaan besar. Pengujian dan benchmark tetap diizinkan.

Pagar itu penting buat lo yang berniat jualan layanan di atas model ini. Mengunduh bobotnya gratis bukan berarti semua bentuk komersial otomatis bebas. Baca teks lisensinya sebelum lo membangun produk berbayar di atasnya, karena ambang persisnya tidak gue temukan di pengumuman resmi dan gue tidak mau menebak angka dari sumber pihak ketiga.

Satu hal lagi yang mereka tekankan adalah pertahanan siber. Nano diklaim seri di posisi teratas di antara model open weight pada tugas defensif Artificial Analysis Cyber Index, menyamai model yang ukurannya 28 kali lebih besar, sambil tetap jalan di satu GPU. Buat kerja ofensif yang sah seperti red teaming dan uji penetrasi, Mistral membuka program khusus dengan proses verifikasi identitas. Jadi kemampuan tajamnya tidak dilepas begitu saja tanpa gerbang.

## Jadi Lo Mulai Dari Mana

Kalau lo pengembang yang penasaran, urutan paling waras menurut gue begini. Coba dulu lewat API atau OpenRouter selagi harga previewnya murah, ukur kualitasnya di tugas lo sendiri, baru pikirkan unduh bobot kalau memang ada alasan data atau biaya jangka panjang. Pengguna berbayar Mistral Vibe juga sudah kebagian akses previewnya menurut pengumuman resmi.

Kalau lo cuma mengikuti arah industrinya, berita ini tetap penting. Kemarin blog ini membahas [Hydra 1 Flash dari Perplexity](/artikel/perplexity-hydra-1-flash-model-riset-open-weight/) yang bobotnya dibuka dengan lisensi MIT. Hari ini Mistral datang dengan model yang lebih kecil, lebih murah, dan dilatih bareng NVIDIA. Arahnya sama. Model terbuka makin mendekati kemampuan model tertutup, dan yang makin menentukan bukan lagi siapa paling besar, melainkan siapa paling efisien per dolar dan per GPU.

Yang perlu lo ingat cuma satu labelnya. Preview. Mistral sendiri bilang perbaikan lanjutan sedang disiapkan, dan tanggal versi finalnya belum diumumkan. Pakai buat belajar dan menguji silakan. Bangun sistem kritis di atasnya hari ini juga, itu keputusan yang sebaiknya lo tunda sampai label previewnya lepas.

## Sumber

- [Pengumuman resmi Mistral 5 Nano dan Flash](https://mistral.ai/news/mistral-5/)
- [Kartu model resmi Mistral 5 Nano di Hugging Face](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Dokumentasi resmi Mistral 5 Flash](https://docs.mistral.ai/models/mistral-5-flash)

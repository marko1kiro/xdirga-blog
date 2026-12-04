---
title: "FLUX 3.1 Image Rilis, Gambar 1 MP Jadi dalam 3 Detik"
seoTitle: "FLUX 3.1 Image Rilis, Gambar 1 MP Jadi dalam 3 Detik"
seoDescription: "FLUX 3.1 Image rilis 3 Desember 2026, gambar 1 MP jadi dalam 3 detik, edit pakai mask, harga mulai $0,015 per gambar dan diskon 50 persen sampai 17 Desember."
description: "FLUX 3.1 Image rilis 3 Desember 2026, gambar 1 MP jadi dalam 3 detik, edit pakai mask, harga mulai $0,015 per gambar dan diskon 50 persen sampai 17 Desember."
category: berita
tags: ["FLUX 3.1", "Black Forest Labs", "AI Gambar", "Image Editing", "Berita"]
author: xdirga
publishedAt: 2026-12-04T17:15:00+07:00
status: published
featured: false
trending: false
cover: /covers/flux-3-1-image.jpg
coverAlt: "Ilustrasi abstrak sapuan kuas magenta bercahaya dan deretan bingkai gambar kosong beraksen cyan di atas latar teal gelap, tanpa teks dan tanpa karakter"
---

Foto katalog itu sudah beres. Pencahayaan pas, komposisi pas, klien sudah setuju. Lalu datang satu permintaan kecil, ganti warna tasnya dari cokelat jadi hitam. Lo buka AI image editor, ketik perintahnya, dan yang keluar malah foto baru yang beda total. Label produknya berubah, bayangannya geser, latarnya ikut keubah. Lo ulang lagi, hasilnya tetap tidak bisa ditebak. Buat katalog yang isinya ratusan foto, cara kerja seperti ini bikin frustrasi.

Black Forest Labs, lab di balik keluarga model FLUX, coba menyelesaikan masalah itu lewat FLUX 3.1 Image yang mereka rilis 3 Desember 2026. Model ini tersedia hari itu juga di Image Studio dan lewat API BFL. Janji besarnya ada dua. Gambar 1 MP selesai dalam 3 detik, dan editnya tidak merusak bagian gambar yang tidak lo sentuh.

## Tiga Detik Buat Satu Gambar, Itu Klaimnya

Angka kecepatan yang dibawa BFL memang bikin alis naik. Satu gambar 1 MP digenerate atau diedit dalam waktu sekitar 3 detik, dan gambar 16 MP alias 4K selesai di bawah 15 detik. Itu klaim dari blog resmi mereka, dan kalimat persisnya begini, model ini menghasilkan gambar dari 1 MP dalam 3 detik sampai 16 MP dalam waktu di bawah 15 detik.

Tapi ada catatan yang wajib lo baca sebelum percaya mentah mentah. Grafik kecepatan di halaman pengumuman yang sama menunjukkan rentang yang lebih lebar di resolusi 4K, yaitu 13,0 sampai 20,5 detik buat generate dan edit. Jadi angka di bawah 15 detik itu ujung terbaiknya, kemungkinan besar di mode fast dan kondisi ideal, bukan jaminan di setiap request. Buat gambar 1 MP angkanya konsisten, 2,7 sampai 4,5 detik di kedua mode. Buat 4K, siap siap saja kalau ternyata butuh 20 detik.

Soal kualitas, BFL mengklaim model ini naik 14 peringkat dari FLUX 3 di ranking Elo pihak ketiga dan sekarang berada di atas Nano Banana 2.1 dari Google. Itu klaim vendor atas papan skor orang lain, jadi bagian ini juga butuh pembanding independen. Pembandingnya ada di bagian bawah artikel ini.

## Editnya Beda, Lo Kuas Dulu Baru Cerita

Fitur yang paling membedakan FLUX 3.1 dari pendahulunya bukan kecepatannya, tapi cara editnya. Lo bisa menguas area yang mau diubah, lalu menulis perintah buat area itu saja. Area yang dikuas membentuk mask yang memberi tahu model piksel mana saja yang boleh berubah. Semua yang ada di luar mask tetap utuh.

Contoh dari pengumuman resminya gampang kebayang. Satu kursi di barisan kursi auditorium diubah jadi kuning terang, sementara kursi lain dan seluruh ruangan tidak berubah. Jaket di foto orang diganti tanpa mengubah latar pegunungan berkabut di belakangnya. Buat foto produk, ini cara kerja yang jauh lebih masuk akal daripada generate ulang satu frame penuh dan berharap bagian yang sudah benar tidak ikut berubah.

Selain mask, ada dua kontrol lain yang ikut main. Lo bisa menulis kode warna heksadesimal langsung di perintah, misalnya ganti warna bangunan jadi biru gelap dengan kode tertentu, dan lo bisa menggambar bounding box buat menunjukkan di mana sebuah objek atau edit harus ditempatkan. API BFL menerima 1 sampai 32 bounding box per request. Teks di dalam gambar juga bisa diubah, diterjemahkan, atau ditambah sambil mempertahankan huruf dan gaya yang sudah ada. Buat yang bikin poster, label, atau papan nama toko, kemampuan ini yang paling terasa gunanya.

## Satu Request Bisa Bawa 10 Referensi Sekaligus

FLUX 3.1 menerima sampai 10 gambar referensi dalam satu request. Lo bisa menaruh satu produk di latar baru, merakit satu outfit dari foto pakaian yang terpisah pisah, atau menjaga satu karakter dan satu objek tetap konsisten di banyak edit berurutan. BFL menyebut model ini dilatih buat menjaga subjek tetap konsisten di banyak edit, jadi katalog produk atau storyboard bisa diskalakan tanpa tiap frame kelihatan seperti produk yang berbeda.

Satu referensi kedua juga bisa dipakai sebagai sumber gaya. Lo kasih satu gambar sebagai konten dan satu gambar lain sebagai gaya, lalu model menerapkan gaya itu sambil mempertahankan isi dan komposisi gambar pertama. Perintah teksnya sendiri bisa mengubah cuaca, musim, pencahayaan, sampai arah pandang orang di foto.

Buat yang kerja visual, ada satu fitur kecil yang diam diam penting. Web grounding. Model bisa mencari referensi dunia nyata buat landmark, spesies, dan objek bernama sebelum generate. Pengaturannya ada tiga, mati, otomatis, atau dipaksa. Defaultnya mati, jadi model tidak mencari apa pun kecuali lo yang menyalakannya.

Resolusinya fleksibel. Output bisa 0,25 sampai 16,82 MP, 15 preset rasio aspek, sisi terpendek minimal 177 piksel, dan rasio aspek sampai 8 banding 1. Format hasilnya JPEG sebagai default atau PNG kalau lo yang memilih.

## Harga Per Gambar, Bukan Per Bulan

FLUX 3.1 tidak dijual sebagai langganan. Lo bayar per gambar, dan generate serta edit harganya sama. Ada dua mode dengan fitur yang sama, bedanya cuma keseimbangan kecepatan dan detail. Mode fast buat volume besar, mode quality buat tipografi, detail halus, dan konsistensi multi referensi.

| Resolusi | Fast | Quality |
| --- | --- | --- |
| 1 MP | $0,015 | $0,030 |
| 2 MP | $0,024 | $0,042 |
| 4 MP | $0,040 | $0,060 |
| 8 MP | $0,066 | $0,130 |
| 12 MP | $0,089 | $0,203 |
| 16 MP | $0,110 | $0,280 |

Harga di tabel ini harga daftar resmi BFL per gambar, dan gambar input sudah termasuk di harga itu. Jadi lo tidak kena tagihan tambahan buat gambar referensi yang lo upload.

Ada promo peluncuran yang jalan otomatis. Diskon 50 persen dari 3 sampai 17 Desember 2026, lalu 25 persen dari 17 sampai 31 Desember 2026. Selama masa promo, gambar 1 MP mode fast cuma $0,0075 dan mode quality $0,015.

Biar kebayang, ini hitung hitungan redaksi dari harga resmi di atas. Buat 100 gambar 1 MP mode fast, biayanya $1,50 di harga normal dan $0,75 selama promo. Mode quality untuk jumlah yang sama kena $3,00 normal dan $1,50 promo. Kalau lo butuh 4K, angkanya naik jauh. Seratus gambar 16 MP mode fast kena $11,00 normal dan $5,50 promo, sementara mode quality kena $28,00 normal dan $14,00 promo. Pesan praktisnya jelas, kerjakan draf dan revisi di 1 MP, baru naik ke 4K buat hasil final yang memang butuh resolusi besar.

## Contoh Request API-nya Seperti Ini

Model ini sudah tersedia umum lewat endpoint `POST /v1/flux-3.1-image`. Buat lo yang biasa main API, bentuk requestnya kira kira seperti ini. Contoh di bawah mengikuti parameter yang didokumentasikan resmi di release notes BFL, dan lo tinggal ganti API key serta promptnya.

```bash
curl -X POST https://api.bfl.ai/v1/flux-3.1-image \
  -H "Content-Type: application/json" \
  -H "x-key: $BFL_API_KEY" \
  -d '{
    "prompt": "Foto produk botol parfum kaca di atas meja marmer, cahaya pagi dari jendela",
    "mode": "quality",
    "resolution": "1MP",
    "aspect_ratio": "16:9",
    "output_format": "jpeg"
  }'
```

Parameter yang bisa lo atur antara lain `mode` dengan nilai `quality` atau `fast`, `resolution` dari `auto` sampai `16MP`, `aspect_ratio` dengan 15 preset, `images` buat referensi, `mask` buat mengunci piksel di luar area edit, `bounding_boxes` buat penempatan elemen, `grounding` dengan nilai `off`, `auto`, atau `force`, dan `output_format` dengan nilai `jpeg` atau `png`.

Satu detail operasional yang perlu lo tahu. Menurut liputan Unite.AI atas dokumentasi BFL, request API mengembalikan URL polling buat mengecek status job, dan URL gambar hasilnya bersifat sementara. Jadi kalau lo membangun pipeline, simpan hasilnya ke storage lo sendiri begitu selesai, jangan mengandalkan URL BFL sebagai arsip.

## Peringkat Independen, Bukan Cuma Kata BFL

Klaim Elo dari BFL memang perlu dicek ke papan skor independen. Artificial Analysis, yang menyusun ranking dari voting buta publik, menempatkan FLUX 3.1 mode Quality di peringkat 7 buat text to image dengan skor 1185 dan peringkat 8 buat image editing dengan skor 1171, berdasarkan pembacaan papan skor pada 3 Desember. Mode Fast duduk satu tingkat di bawahnya di kedua papan. Nano Banana 2.1 ada di peringkat 10 dan 12 di papan yang sama.

Posisi 7 dan 8 itu bagus, masuk sepuluh besar di dua kategori, tapi bukan puncak. Papan text to image masih dipimpin model OpenAI. Yang juga layak dicatat, FLUX 3 Image pendahulunya ada di peringkat 23 dan 24, jadi lompatan FLUX 3.1 di papan ini memang besar. Tapi ingat, skor voting mengukur gambar mana yang lebih disukai orang sekilas, bukan apakah label produk lo tetap terbaca setelah diedit. Buat keputusan beli, angka ini penyeimbang yang sehat, bukan vonis akhir.

## Yang Belum Bisa Lo Lakukan

Ada dua batasan yang perlu lo pegang sebelum buru buru pindah. Yang pertama soal akses. FLUX 3.1 hanya tersedia lewat Image Studio dan API. Tidak seperti saudaranya FLUX 3 Image Klein yang open weight dan bisa diunduh dari Hugging Face, bobot FLUX 3.1 tidak dibuka. Perusahaan yang mau model khusus bisa melisensikan bobot FLUX dan fine tune di infrastruktur sendiri dengan bantuan engineer BFL, tapi itu jalur lisensi bisnis, bukan unduhan gratis.

Yang kedua soal harga. Model ini berbayar dari gambar pertama. Pengumuman resmi tidak menyebut paket gratis atau kredit percobaan, jadi kalau lo mau coba, siapkan kartu dan mulai dari mode fast di 1 MP selama masa promo. Itu cara termurah buat merasakan langsung apakah klaim kecepatan dan konsistensinya cocok sama workflow lo.

## Buat Siapa Model Ini Masuk Akal

Kalau kerja lo adalah bikin dan revisi gambar dalam jumlah besar, katalog toko online, materi iklan, atau storyboard yang karakternya harus konsisten, FLUX 3.1 layak dicoba minggu ini juga, selagi diskon 50 persen masih jalan. Mask editing dan multi referensi menyelesaikan masalah yang selama ini bikin AI image editor terasa seperti mesin slot.

Kalau lo cuma butuh satu dua gambar sesekali, atau kerja lo menuntut hasil 4K dalam jumlah besar, hitung dulu pakai tabel di atas. Di 4K mode quality, satu gambar kena $0,28, dan seratus gambar sudah $28. Buat pemakaian sesekali, [Leonardo dan Canva](/artikel/ai-gambar-gratis-leonardo-canva-gemini/) mungkin tetap lebih hemat karena ada jalur gratisnya. Dan kalau lisensi gambar buat jualan yang lo kejar, baca dulu [aturan pakai gambar AI buat jualan](/artikel/gambar-ai-gratis-boleh-dipakai-jualan-cek-lisensi/) sebelum lo memakai hasil generate buat produk komersial.

Yang jelas, Desember ini jadi bulan yang ramai buat model gambar. FLUX 3.1 datang di hari yang sama dengan [MiniMax M4](/artikel/minimax-m4-model-flagship-baru/) dan di minggu yang sama dengan deretan rilis lain. Buat lo yang bikin konten, kabar baiknya satu, pilihan makin banyak dan harganya makin ditekan ke bawah. Kabar yang perlu diingat, klaim kecepatan dan ranking tetap harus dicek sendiri di workflow lo, karena angka di pengumuman dan angka di tagihan lo belum tentu sama.

## Sumber

- [Black Forest Labs, Introducing FLUX 3.1 Image, 3 Desember 2026](https://bfl.ai/blog/flux-3-1)
- [Black Forest Labs, Release Notes FLUX 3.1 Image](https://docs.bfl.ml/release-notes)
- [Unite.AI, Black Forest Labs Releases FLUX 3.1 Image with 4K Editing](https://www.unite.ai/black-forest-labs-releases-flux-3-1-image-with-4k-editing/)
- [Creative AI News, FLUX 3.1 Image vs Nano Banana 2.1: Price and Rank](https://www.creativeainews.com/articles/flux-3-1-image-price-rank-nano-banana-2026/)

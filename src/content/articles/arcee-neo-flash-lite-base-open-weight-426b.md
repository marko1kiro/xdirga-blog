---
title: "Arcee Neo Flash dan Lite Dibuka Gratis, Bobotnya 426B"
seoTitle: "Arcee Neo Flash dan Lite Dibuka Gratis, Bobotnya 426B"
seoDescription: "Arcee membuka Neo-Flash-Base 426B dan Neo-Lite-Base 206B secara gratis pada 1 Januari 2027. Cek isi rilisnya dan kenapa keduanya belum bisa lo ajak chat."
description: "Arcee membuka Neo-Flash-Base 426B dan Neo-Lite-Base 206B secara gratis pada 1 Januari 2027. Cek isi rilisnya dan kenapa keduanya belum bisa lo ajak chat."
category: berita
tags: ["arcee neo", "neo-flash-base", "neo-lite-base", "model open weight", "hugging face", "mixture of experts"]
author: xdirga
publishedAt: 2027-01-02T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/arcee-neo-flash-lite-base-open-weight-426b.jpg
coverAlt: "Dua menara server abstrak magenta dan cyan dengan cincin cahaya berputar di ruang teal gelap tanpa karakter dan tanpa teks"
---

Awal tahun biasanya sepi rilis model. Arcee malah membuka tahun dengan dua berkas bobot sekaligus pada 1 Januari 2027, namanya Neo-Flash-Base dan Neo-Lite-Base, dan keduanya bisa diunduh gratis dari Hugging Face.

Dua model ini adalah rilis pertama dari Arcee Neo yang disebut pembuatnya sebagai generasi kedua model bahasa pretrained mereka. Kedengarannya seperti bahan chatbot baru yang siap lo pakai malam ini juga. Kenyataannya lebih mentah dari itu, dan justru di situlah lo perlu membaca beritanya pelan pelan sebelum ikut membagikan judulnya.

## Yang Kecil Saja Sudah 206 Miliar Parameter

Neo-Lite-Base membawa total 206 miliar parameter, sedangkan Neo-Flash-Base naik ke 426 miliar parameter. Keduanya memakai arsitektur mixture of experts yang jarang aktif, artinya hanya sebagian kecil parameter yang bekerja untuk tiap token. Lite mengaktifkan 4,07 miliar parameter per token dan Flash mengaktifkan 7,04 miliar parameter dalam satu lintasan penuh.

Pola mengaktifkan sebagian kecil parameter ini mirip gagasan di balik [River-1-Base yang bobotnya dibuka ke publik](/artikel/river-1-base-model-open-weight-2-66t-empat-orang/) kemarin, hanya skalanya di sini lebih kecil. Persamaannya berhenti di gagasan itu. Arcee membagi rilisnya jadi dua ukuran sekaligus, jadi pembangun model turunan bisa memilih mulai dari yang 206 miliar atau langsung ke yang 426 miliar.

| Ukuran resmi | Neo-Lite-Base | Neo-Flash-Base |
| --- | --- | --- |
| Total parameter | 206 miliar | 426 miliar |
| Parameter aktif per token | 4,07 miliar | 7,04 miliar per lintasan |
| Konteks maksimum | 524.288 token | 524.288 token |
| Lapisan transformer | 40 lapisan | 48 lapisan |
| Pakar per lapisan MoE | 512 pakar routed | 576 pakar routed |
| Unduhan BF16 | Sekitar 413 GB | Sekitar 852 GB |
| Unduhan prepacked EP4 | Sekitar 215 GB | Sekitar 340 GB |

Tabel itu gue susun dari dua model card resmi Arcee. Router di kedua model hanya memilih empat pakar routed untuk tiap token, ditambah satu pakar bersama yang selalu ikut bekerja. Jadi angka totalnya memang raksasa, tetapi ongkos hitung per tokennya jauh lebih kecil daripada kesan pertama yang lo dapat dari judul berita.

## Flash Muter di Tengah, Lite Tidak

Perbedaan paling menarik di antara keduanya ada di cara Flash memakai lapisannya. Flash punya 48 lapisan, tetapi 24 lapisan tengahnya dilewati tiga kali untuk tiap token dengan bobot yang sama. Dua belas lapisan pertama dan dua belas lapisan terakhir hanya dilewati sekali. Hasilnya kedalaman efektifnya menjadi 96 lapisan tanpa harus menyimpan bobot untuk 96 lapisan berbeda.

Arcee menyebut teknik itu layer looping. Karena lapisan tengah dijalankan berulang, total aktivasi bobot per token di Flash naik menjadi 13,19 miliar bila dua lintasan tambahannya ikut dihitung. Angka 7,04 miliar yang sering dikutip laporan lain adalah hitungan satu lintasan saja, jadi lo jangan kaget kalau menemukan dua angka aktif yang berbeda untuk model yang sama.

Lite tidak memakai putaran itu. Model cardnya tidak menyebut looping sama sekali dan arsitekturnya tercatat berbeda dari Flash. Yang diubah Arcee di Lite adalah jumlah pakarnya, naik dua kali lipat dari 256 pakar per lapisan di Trinity Large menjadi 512 pakar, sementara routernya tetap memilih empat pakar saja. Jadi dua model ini bukan sekadar versi besar dan versi kecil dari resep yang sama. Keduanya menguji jalan yang berbeda untuk membuat model besar terasa lebih ringan.

## Data Latihnya Beda Jauh, Konteksnya Sama Panjang

Flash dilatih memakai 18 triliun token. Tahap awalnya 15 triliun token pada konteks 64K, lalu dilanjutkan 3 triliun token mid training pada konteks 512K. Layer loopingnya baru dinyalakan pada 7,5 triliun token terakhir, termasuk seluruh tahap mid training itu. Kode menyumbang sekitar 40 persen token pretrainingnya, lengkap dengan pasangan repositori dan pull request serta contoh sintetis seperti walkthrough dan tanya jawab.

Lite justru dilatih memakai 65 triliun token dengan data sintetis untuk memperluas korpus latihnya. Angkanya jauh lebih besar dari Flash, tetapi model cardnya tidak merinci pembagian tahapnya seperti Flash. Laporan teknis lengkap untuk keduanya masih dijanjikan menyusul, jadi rincian resep datanya memang belum bisa lo bedah sekarang.

Yang sama dari keduanya adalah jendela konteksnya yang mencapai 524.288 token atau 512K. Buat lo yang belum kebayang kenapa angka konteks menentukan seberapa banyak dokumen yang bisa dibaca model dalam sekali jalan, artikel soal [token dan context window yang bikin chat AI tiba tiba lupa](/artikel/token-context-window-kenapa-chat-ai-tiba-tiba-lupa/) menjelaskan dasarnya tanpa bahasa teknis yang berlebihan.

## Gratis Diunduh Bukan Berarti Siap Ngobrol

Bagian ini yang paling sering hilang dari judul berita. Keduanya adalah model base untuk melengkapi teks dan bahan penyetelan lanjutan. Model card resminya menegaskan checkpoint ini belum dilatih mengikuti instruksi, jadi promptnya harus berupa teks biasa tanpa template chat. Lo tidak bisa memperlakukannya seperti chatbot yang tinggal ditanya lalu menjawab rapi.

Arcee memang berencana merilis versi post trained menyusul, tetapi tanggalnya belum diumumkan. Laporan independen yang gue baca juga menegaskan versi chatnya belum dirilis dan klaim kualitasnya belum dicek pihak luar perusahaan. Bagian evaluasi di model card hanya menampilkan judul uji tanpa angka yang bisa gue kutip, jadi artikel ini sengaja tidak memuat skor apa pun. Kalau lo menemukan angka benchmark Neo beredar, minta dulu sumber pengujinya sebelum percaya.

Soal lisensi, kedua model dirilis di bawah OpenMDW versi 1.1. Bobotnya terbuka dan gratis diunduh, tetapi gue tidak merinci isi lisensinya di sini karena teks lisensi lengkapnya tidak ikut gue buka dalam riset artikel ini. Buat pemakaian komersial, membaca lisensinya sendiri tetap wajib sebelum lo membangun produk di atasnya.

## Ukuran Berkasnya Tetap Bukan Buat Laptop Rumahan

Parameter aktif yang kecil tidak mengubah ukuran berkas yang harus lo simpan. Unduhan BF16 Lite saja sekitar 413 GB dan Flash sekitar 852 GB. Format prepacked EP4 lebih ramping, sekitar 215 GB untuk Lite dan 340 GB untuk Flash, tetapi format itu ditujukan untuk inferensi vLLM dengan paralelisme pakar empat arah. Konfigurasi resmi yang diuji Arcee berjalan di empat GPU NVIDIA GB300.

Buat gambaran, perintah resmi untuk mengambil bobot BF16 Lite dari Hugging Face bentuknya begini.

```bash
hf download arcee-ai/Neo-Lite-Base --local-dir ./Neo-Lite-Base --exclude "prepacked/*"
```

Perintah itu benar dari model card resminya, tetapi menjalankannya berarti lo siap menampung ratusan gigabyte dan punya perangkat keras kelas server untuk memuatnya. Buat pengalaman AI lokal yang masuk akal di laptop sendiri, jalur seperti [Ollama buat menjalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) masih jauh lebih waras untuk dicoba hari ini.

Jadi nilai berita ini bukan di tangan pengguna biasa, melainkan di tangan pembangun. Dua fondasi model besar sekarang tersedia terbuka dengan konteks 512K, satu menguji layer looping dan satu menguji pakar yang jauh lebih banyak, dan siapa pun yang punya infrastruktur bisa menyetelnya jadi model turunan sendiri. Apakah hasilnya nanti bagus, itu baru bisa dijawab sesudah versi post trainednya keluar dan ada penguji luar yang mengukurnya. Sumber bacaan lo bisa mulai dari [model card resmi Neo-Flash-Base](https://huggingface.co/arcee-ai/Neo-Flash-Base), [model card resmi Neo-Lite-Base](https://huggingface.co/arcee-ai/Neo-Lite-Base), dan [laporan Leverage AI soal rilis 1 Januari ini](https://news.leverageai.io/reports/2027-01-02-daily/arcee-releases-two-free-base-models-neo-flash-and-neo-lite).

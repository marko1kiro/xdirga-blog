---
title: "Grok 5 Beta Rilis, Model 1,8T yang Muter Lapisan Sendiri"
seoTitle: "Grok 5 Beta Rilis, Model 1,8T yang Muter Lapisan Sendiri"
seoDescription: "Grok 5 beta rilis 31 Desember 2026 sebagai looped transformer 1,8 triliun parameter. Ini skor independennya, harga API beta, dan cara aksesnya buat lo."
description: "Grok 5 beta rilis 31 Desember 2026 sebagai looped transformer 1,8 triliun parameter. Ini skor independennya, harga API beta, dan cara aksesnya buat lo."
category: berita
tags: ["grok 5", "spacex super intelligence", "model ai beta", "looped transformer", "harga api ai", "artificial analysis"]
author: xdirga
publishedAt: 2027-01-02T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/grok-5-beta-model-1-8t-looped-transformer.jpg
coverAlt: "Cincin cahaya magenta dan cyan berputar di atas deretan rak server teal gelap tanpa karakter dan tanpa teks"
---

Sebelas hari. Itu waktu yang dibutuhkan SpaceX Super Intelligence buat melatih Grok 5 menurut pengumuman resminya pada 31 Desember 2026, dan modelnya sekarang dibuka dalam bentuk beta buat pekerjaan coding, engineering, dan knowledge work.

Angka sebelas hari itu gampang bikin lo salah baca seolah modelnya kecil. Grok 5 justru memuat 1,8 triliun parameter dan dilatih memakai 100 triliun token. Yang membuatnya beda dari rilis model raksasa lain yang belakangan ini ramai, misalnya [River-1-Base yang bobotnya dibuka ke publik](/artikel/river-1-base-model-open-weight-2-66t-empat-orang/), adalah Grok 5 tetap tertutup dan lo hanya bisa masuk lewat pintu beta.

## Sebelas Hari di Dua Ratus Dua Puluh Ribu GPU

Trainingnya berjalan di 220.000 GPU NVIDIA dan Grok 5 disebut sebagai model pertama yang memakai stack C++ baru mereka. Arsitekturnya dirancang khusus buat rak NVIDIA GB300 NVL72, dengan operasi dijadwalkan menyebar ke 72 GPU dalam satu rak.

Detail yang jarang dibuka perusahaan lain ikut mereka umbar. Tiap rak GB300 NVL72 punya rating daya 136 kilowatt, dan selama training Grok 5 median rack berjalan di 86 persen dari daya rated itu. Pipeline data barunya diklaim mengubah data mentah jadi data training berkualitas 10 kali lebih cepat, sementara eksperimen supervised fine tuning skala penuh sekarang selesai di bawah 30 menit.

Buat lo yang membaca berita model tiap minggu, pola ceritanya bergeser pelan pelan. Dulu yang dijual cuma ukuran parameter. Sekarang kecepatan training dan efisiensi rack ikut jadi bahan pamer, karena di situlah biaya rilis berikutnya ditentukan.

## Muter Lapisan yang Sama Itu Maksudnya Apa

Grok 5 disebut looped transformer. Sederhananya sebagian lapisan model dipakai berulang untuk tiap token, jadi kedalaman hitungnya bertambah tanpa harus menyimpan bobot baru sebanyak lapisan tambahan itu. Pengumuman resminya tidak membuka berapa kali putarannya, jadi jangan percaya angka putaran dari akun mana pun yang tidak menunjuk ke dokumen resmi.

Efek sampingnya terasa di mesin penyajian jawaban. Karena model looped menjalankan lebih banyak lapisan per token, overhead kecil di tiap langkah cepat menumpuk. SpaceX Super Intelligence menjawabnya dengan mesin inferensi buatan sendiri dan mengklaim armadanya sekarang melayani 5 kali lebih banyak token per GPU dibanding era Grok 4.7. Klaim itu masih klaim pembuat, belum ada reproduksi independen yang gue temukan saat artikel ini ditulis.

Di sisi pemakaian, mereka mengklaim Grok 5 sekitar 25 sampai 40 persen lebih cepat per giliran di Grok Bot dan respons pertamanya tiba sekitar 60 persen lebih cepat. Model ini memang diarahkan ke masalah sulit di engineering, matematika, dan sains, termasuk desain chip, flight software, dan simulasi kendaraan.

## Skor Independennya Naik Jauh, Posisi Puncaknya Belum

Bagian yang paling bisa lo pegang adalah skor Artificial Analysis. Penguji independen itu memberi Grok 5 nilai 60 di Intelligence Index, naik 25 poin dari Grok 4.7 yang berhenti di 34. Lompatan sebesar itu dalam satu generasi jarang kejadian, dan posisinya sekarang peringkat keempat di belakang Claude Opus 5.6, Claude Fable 5.2, dan GPT-6.3 Astra.

Sisanya perlu lo baca dengan label yang benar. SpaceX Super Intelligence mengklaim Grok 5 melampaui semua model publik di benchmark engineering SpaceX dan Tesla dunia nyata, mencetak rekor baru di TeslaBench, dan meraih skor tertinggi di tes guidance navigation and control dari masalah roket reusable mereka. Semua itu tes buatan rumah sendiri, jadi perlakukan sebagai klaim pembuat sampai ada pihak luar yang mengulanginya.

| Ukuran | Grok 5 Beta | Pembanding |
| --- | --- | --- |
| Skor Artificial Analysis Intelligence Index | 60 | Grok 4.7 di 34 |
| Biaya per tugas CodeBench 4.1 menurut tabel resmi | 4,27 dolar | Opus 5.6 di 15,62 dolar |
| Biaya per tugas AA Briefcase menurut tabel resmi | 7,93 dolar | GPT-6.3 Astra di 17,58 dolar |
| Biaya per tugas OfficeQA Pro V2 menurut tabel resmi | 3,13 dolar | Claude Fable 5.2 sekitar 8 dolar |

Tabel biaya itu juga dari pengumuman resmi mereka, jadi angka pembandingnya dipilih oleh pihak yang sedang jualan. Skor 60 dari Artificial Analysis tetap jadi jangkar paling netral di artikel ini.

## Hitungan Sendiri Buat Biaya Beta Lo

Harga API resminya 2 dolar per sejuta token input, 6 dolar per sejuta token output, dan 0,2 dolar per sejuta token cached. Selama beta semua harga API dipotong 50 persen dan batas pemakaiannya disebut jauh lebih tinggi. Supaya kebayang, gue hitung tiga skenario pemakaian sebulan memakai harga resmi itu.

| Skenario sebulan | Token input | Token output | Harga normal | Harga selama beta |
| --- | --- | --- | --- | --- |
| Coba coba santai | 1 juta | 200 ribu | 3,2 dolar | 1,6 dolar |
| Asisten coding harian | 20 juta | 4 juta | 64 dolar | 32 dolar |
| Beban tim kecil | 100 juta | 20 juta | 320 dolar | 160 dolar |

Hitungan ini belum memasukkan token cached yang jauh lebih murah, jadi beban nyata lo bisa lebih rendah kalau banyak konteks yang berulang. Konteks panjang 1 juta token juga dijanjikan tersedia sesudah beta dengan harga 3 kali harga standar. Kalau lo masih bingung kenapa token dan konteks menentukan tagihan, artikel soal [token dan context window yang bikin chat AI tiba tiba lupa](/artikel/token-context-window-kenapa-chat-ai-tiba-tiba-lupa/) menjelaskan dasarnya dengan bahasa santai.

## Pintu Masuknya Masih Setengah Tertutup

Nama beta di sini bukan hiasan. Lo harus mendaftar buat ikut beta dan berbagi masukan, sementara pelanggan enterprise diminta menghubungi tim akun mereka. Dokumentasi API yang dikutip laporan pendukung menyebut akses API selama beta terbatas buat tim enterprise terpilih, dengan jendela 576.000 token. Tanggal rilis umum belum diumumkan sama sekali.

Detail evaluasi keamanannya juga belum keluar. Pengumuman resmi hanya menjanjikan penjelasan lebih lengkap di model card yang akan datang, jadi untuk sekarang lo belum bisa menilai sendiri hasil uji keamanan mereka. Buat lo yang butuh alat coding hari ini juga, pilihan yang sudah bisa dipakai tetap ada di [panduan AI coding gratis](/artikel/ai-coding-gratis-copilot-cursor-codex/) sambil menunggu pintu Grok 5 dibuka lebih lebar.

Langkah paling masuk akal buat lo sekarang sederhana saja. Daftar beta kalau pekerjaan lo memang berat di coding atau engineering, lalu uji modelnya di tugas asli lo sendiri dan bandingkan hasilnya dengan alat yang lo pakai hari ini. Skor 60 itu menjanjikan, tapi keputusan pindah tetap harus lahir dari pekerjaan lo, bukan dari tabel perusahaan lain. Sumber bacaan lo bisa mulai dari [pengumuman resmi Grok 5](https://spacexsi.com/news/grok-5) dan [laporan AI Seeker soal skor Artificial Analysis](https://aiseeker.dev/en/models/grok-5-beta-looped-1-8t-benchmarks/).

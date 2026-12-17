---
title: "Gemini Live Duplex 1 Bisa Nyela di Tengah Kalimat Sambil Lihat Kamera Lo"
seoTitle: "Gemini Live Duplex 1 Bisa Nyela di Tengah Kalimat Sambil Lihat Kamera Lo"
seoDescription: "Google merilis Gemini Live Duplex 1 dan Gemini Live 1 pada 16 Desember 2026. Satu bisa melihat mendengar dan bicara bersamaan, satu lagi masuk aplikasi Gemini."
description: "Google merilis Gemini Live Duplex 1 dan Gemini Live 1 pada 16 Desember 2026. Satu bisa melihat mendengar dan bicara bersamaan, satu lagi masuk aplikasi Gemini."
category: berita
tags: ["Gemini Live Duplex 1", "Gemini Live 1", "Google DeepMind", "AI suara", "Google AI Studio"]
author: xdirga
publishedAt: 2026-12-17T12:35:00+07:00
status: published
featured: false
trending: false
cover: /covers/gemini-live-duplex-1-bisa-nyela-sambil-lihat-kamera.jpg
coverAlt: "Ilustrasi tiga jalur gelombang suara dan bingkai kamera magenta cyan yang berjalan sejajar di latar teal gelap, tanpa teks dan tanpa karakter"
---

Lo lagi ngomong, belum selesai, terus teman ngobrol lo nyeletuk. Bukan motong kasar. Dia ngasih tanda dia ngikutin, lalu nyela pas lo salah sebut angka. Percakapan manusia memang berantakan kayak gitu, dan justru di situlah AI suara selama ini terasa kaku. Lo selesai bicara, dia menjawab, lo bicara lagi. Rapi, tapi tidak hidup.

Google mencoba membongkar pola giliran itu lewat dua model yang diumumkan 16 Desember 2026. Namanya Gemini Live 1 dan Gemini Live Duplex 1. Keduanya berbagi fondasi yang ditingkatkan dari Gemini 4 Live, dengan suara yang diklaim lebih hangat dan pemahaman video serta layar secara real time. Bedanya ada di peran. Live 1 adalah mesin produksi buat agen suara skala global. Duplex 1 adalah model full duplex pertama Google yang bisa melihat, mendengar, dan bicara pada saat yang sama.

## Tiga Jalur Jalan Bareng, Bukan Gantian

Cara paling gampang membayangkan Duplex 1 adalah melihat jalurnya. Di model suara biasa, mikrofon lo dan suara AI bergantian memakai panggung. Di Duplex 1, tiga aliran berjalan sejajar dan tidak ada yang wajib berhenti supaya yang lain bisa jalan.

```text
Video kamera atau layar lo  ────────────────────────► terus dilihat
Suara lo                    ────────────────────────► terus didengar
Suara Gemini                ────────────────────────► bisa bicara kapan pun
Waktu                       ────────────────────────►
```

Google menjelaskan cara kerjanya sebagai anyaman audio masuk, video live, dan ucapan model sendiri jadi satu aliran berkelanjutan. Karena alirannya tidak putus, model tetap menonton kamera atau layar lo bahkan saat dia sedang bicara. Jadi lo bisa menunjukkan sesuatu di depan kamera, dia bereaksi saat itu juga, dan lo bisa langsung mengoreksi arah obrolannya tanpa menunggu dia selesai ceramah.

Detail kecilnya yang bikin beda ada di perilaku ngobrolnya. Lo bisa berpikir keras keras, berhenti di tengah kalimat, atau menyelipkan anggukan singkat tanpa menghentikan alur pikirnya. Dia juga memberi isyarat mendengar pendek seperti mm hmm atau right, kadang tawa kecil, supaya lo tahu dia mengikuti. Lalu bagian yang paling berani, dia bisa menyela di tengah pikiran buat menangkap kesalahan, melawan argumen lo di debat langsung, atau bereaksi saat lo lagi brainstorming dan saling mengkritik ide.

Blog ini sebelumnya membahas [Gemini Live yang bisa mengetik sambil ngobrol](/artikel/gemini-live-bisa-ngetik-sambil-ngobrol/). Itu perbaikan antarmuka. Duplex 1 ini perbaikan yang lebih dalam, karena yang diubah adalah giliran bicaranya sendiri.

## Angka Benchmarknya, Baca Sama Konteksnya

Google menaruh Duplex 1 di peringkat pertama Artificial Analysis Speech to Speech Index saat debut, sementara Live 1 naik ke peringkat ketiga. Indeks itu mengukur model dialog audio dari penyelesaian tugas, penalaran, dan preferensi manusia. Jadi peringkatnya bukan cuma soal suara enak didengar, tapi juga soal tugasnya beres atau tidak.

Buat urusan nyela menyela, Duplex 1 memimpin Full Duplex Bench v1.5 dengan rata rata 88,4 persen. Tes itu mengukur cara model menangani interupsi, isyarat mendengar, dan obrolan latar. Angka ini klaim dari pengumuman Google yang mengutip benchmark tersebut, jadi perlakukan sebagai hasil ukur resmi mereka, bukan vonis final dari pengalaman semua orang.

Google juga memperkenalkan LiveAV Bench, benchmark baru buat menilai percakapan audio dan video real time sekaligus. Alasannya masuk akal. Benchmark full duplex yang lama kebanyakan menguji audio sendirian, sementara video live hampir tidak terukur. LiveAV Bench menguji apakah giliran bicara dan penanganan interupsi tetap beres saat video mengalir, plus tanya jawab visual real time, pemahaman layar, dan seberapa baik model menghindari halusinasi visual saat adegan berubah.

Di kubu Live 1, angka yang ditonjolkan adalah penyelesaian tugas Tau Bench 3.0 Voice yang naik ke 88,0 persen dari 79,2 persen di model sebelumnya. Live 1 juga diklaim bicara lebih alami saat menjalankan panggilan fungsi bertahap, tanpa mengulang frasa pengisi yang membosankan. Buat agen suara yang harus mengecek data lalu bertindak, narasi yang mulus itu bukan hiasan. Itu yang bikin pengguna tidak merasa digantung.

## Dua Model, Dua Pintu Masuk yang Beda

Bagian ini yang paling sering bikin orang salah paham, jadi gue pisahkan dengan tabel. Datanya dari halaman resmi Google DeepMind dan halaman harga Gemini API yang gue cek 17 Desember 2026.

| Hal | Gemini Live Duplex 1 | Gemini Live 1 |
| --- | --- | --- |
| Peran utama | Kolaborator real time yang aktif mendengar dan menyela | Agen suara produksi skala global |
| Status | Model eksperimental | Ketersediaan umum |
| Bahasa | Dioptimalkan terutama buat Inggris | Lebih dari 70 bahasa |
| Pilihan suara | Lebih dari 2.000 suara | Lebih dari 2.000 suara |
| Jendela konteks masuk | 64 ribu token | 128 ribu token |
| Pintu akses | Google AI Studio dan Gemini API | Gemini API, aplikasi Gemini, Google AI Studio |

Perhatikan baris bahasa baik baik. Duplex 1 dioptimalkan terutama buat bahasa Inggris, dan kartu model resminya bilang performa, konsistensi, dan kualitas suara di bahasa lain bisa bervariasi. Jadi jangan berharap pengalaman ngobrol bahasa Indonesia di Duplex 1 langsung semulus demo bahasa Inggrisnya. Live 1 yang memang disiapkan buat lebih dari 70 bahasa, dan dialah yang masuk ke Gemini Live di aplikasi Gemini di HP.

Di aplikasi, Live 1 menggerakkan pembaruan besar Gemini Live. Google menyebut percakapan yang lebih cair sambil menangani tugas secara asinkron, misalnya bertindak atas apa yang lo tunjukkan, menyelesaikan pekerjaan setelah lo menutup sesi, dan melepas beberapa tugas sekaligus. Itu nyambung dengan arah agen Gemini yang pernah dibahas di artikel [agen Gemini gratis Google yang belum masuk Indonesia](/artikel/agen-gemini-gratis-google-belum-indonesia/), walaupun ketersediaan tiap fitur tetap harus lo cek di akun dan wilayah lo sendiri.

## Gratis Buat Dicoba, Tapi Meterannya Beda

Kabar baiknya buat pembaca blog ini, halaman harga resmi Gemini API mencantumkan kedua model tersedia di tier gratis dan berbayar, dan keduanya bisa dicoba di Google AI Studio. Live 1 berjalan lewat Live Interactions API dan juga jalur BidiGenerateContent yang sudah ada. Duplex 1 dirilis di v1beta lewat Live Interactions API dengan WebRTC dan WebSocket, lengkap dengan pemanggilan alat asinkron dan grounding Google Search.

Meteran bayarnya yang beda jauh dan wajib lo pahami sebelum iseng membangun aplikasi. Live 1 di tier berbayar dihitung per token, audio masuk 3 dolar per satu juta token atau sekitar 0,005 dolar per menit, audio keluar 12 dolar per satu juta token atau 0,018 dolar per menit. Duplex 1 dihitung per waktu sesi. Audio saja 0,09 dolar per menit, audio plus video satu frame per detik 0,105 dolar per menit, ditagih per detik.

Hitungan kasarnya begini, dan ini hitungan gue sendiri dari tarif resmi tadi. Sesi Duplex 1 audio saja selama 10 menit biayanya 0,90 dolar buat waktu sesinya, persis contoh resmi Google, belum termasuk token berpikirnya. Kalau lo ngobrol 30 menit dengan video menyala, waktu sesinya saja 3,15 dolar. Yang bikin jebakan, meteran sesi berjalan sejak terhubung sampai terputus, termasuk saat hening. Google juga menegaskan Duplex 1 tidak dimaksudkan buat aplikasi yang selalu menyala. Jadi sesi yang lupa ditutup itu bukan cuma boros baterai, tapi boros saldo.

Ada satu penghematan yang berlaku di kedua model. Caching konteks implisit sekarang didukung dengan diskon 95 persen buat token masukan yang tersimpan di cache. Buat sesi agen suara yang panjang dan banyak giliran, diskon itu terasa. Buat obrolan iseng lima menit, yang lebih penting tetap disiplin menutup sesi.

## Batas Jujurnya Sebelum Lo Terlalu Semangat

Kartu model resmi kedua model menyebut batas pengetahuan Januari 2025. Keduanya juga bisa berhalusinasi, kadang lambat, dan kadang timeout, seperti model fondasi pada umumnya. Setiap aliran audio dari keduanya membawa watermark SynthID yang tidak terdengar supaya ucapan buatan AI tetap bisa dideteksi. Itu penting, karena model yang bisa menyela dan tertawa kecil makin gampang disangka manusia beneran.

Yang belum diumumkan Google di halaman resmi yang gue baca adalah ketersediaan resmi Indonesia, kuota persis tier gratisnya, dan kualitas bahasa Indonesia Duplex 1. Artikel ini tidak akan mengarang tiga hal itu. Yang bisa lo lakukan sekarang sederhana saja. Buka Google AI Studio, coba Duplex 1 pakai bahasa Inggris sambil menunjukkan layar atau kamera, lalu sengaja sela dia di tengah kalimat dan lihat reaksinya. Di HP, cek apakah Gemini Live lo sudah berubah rasanya karena Live 1. Kalau dua pengalaman itu terasa beda dari AI suara yang menunggu giliran, berarti Google memang baru saja menggeser standar ngobrol sama mesin.

## Sumber

- [Blog resmi Google, Gemini Live 1 and Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)
- [Google DeepMind, Gemini Audio Live dialogue](https://deepmind.google/models/gemini-audio/live-dialogue/)
- [Kartu model resmi Gemini Live Duplex 1](https://deepmind.google/models/model-cards/gemini-live-duplex-1)
- [Kartu model resmi Gemini Live 1](https://deepmind.google/models/model-cards/gemini-live-1)
- [Harga resmi Gemini API](https://aistudio.google.com/docs/pricing)
- [9to5Google, Google launches Gemini Live 1](https://9to5google.com/2026/12/16/gemini-live-duplex-1/)

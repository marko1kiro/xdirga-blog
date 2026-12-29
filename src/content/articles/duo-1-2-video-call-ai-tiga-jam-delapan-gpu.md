---
title: "Duo 1.2, Video Call AI Tiga Jam yang Minta Delapan GPU"
seoTitle: "Duo 1.2, Video Call AI Tiga Jam yang Minta Delapan GPU"
seoDescription: "Duo 1.2 bisa video call AI tiga jam tanpa batas durasi tetap, tapi profil resminya minta delapan GPU dan lisensi bobotnya punya wilayah terlarang."
description: "Duo 1.2 bisa video call AI tiga jam tanpa batas durasi tetap, tapi profil resminya minta delapan GPU dan lisensi bobotnya punya wilayah terlarang."
category: berita
tags: ["duo 1.2", "inclusionai", "video call ai", "full duplex", "open weight"]
author: xdirga
publishedAt: 2026-12-29T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/duo-1-2-video-call-ai-tiga-jam-delapan-gpu.jpg
coverAlt: "Dua jendela panggilan video kosong berisi gelombang suara magenta dan cyan yang terhubung aliran cahaya melingkar di latar teal gelap, tanpa teks dan tanpa karakter"
---

Frame terakhirnya diambil sesudah tiga jam sesi berjalan. Wajah di layar masih orang yang sama, garis pantai di belakangnya juga masih nyambung. Buat model video yang biasanya mulai meleleh sesudah beberapa detik, klaim sesederhana itu justru yang paling berani dari Duo 1.2.

Bobot Duo v1.2 dijadwalkan rilis pada 28 Desember 2026 menurut repo resmi inclusionAI, dalam tiga varian sekaligus. Ada base, ada distilled, dan ada quantized. Duo sendiri adalah model yang terus menangkap masukan audio visual sambil merespons secara real time, jadi percakapannya bisa gantian bicara dan bisa disela seperti video call beneran. Dia juga diklaim bisa improvisasi, tahu kapan berhenti bicara, dan menjawab pertanyaan soal apa yang sedang dia lihat.

## Tiga Jam Itu Klaim Pembuatnya, Bukan Hasil Uji Gue

Repo resminya bilang Duo v1.2 bisa terus menghasilkan video tanpa batas durasi tetap. Bukti yang dipajang adalah empat frame dari satu sesi tiga jam, dan di situ fitur wajah serta latar pantainya disebut tetap konsisten. Itu bukti versi pembuatnya sendiri. Belum ada uji independen yang gue temukan buat menguatkan angka tiga jam itu, jadi perlakukan angka tersebut sebagai klaim rilis, bukan garansi.

Yang berubah di versi ini juga bukan cuma durasi. Pipeline interaksinya ditingkatkan, pengenalan suaranya disebut lebih akurat, dan antarmuka webnya didesain ulang. Generalisasinya diklaim membaik ke berbagai jenis karakter, dari manusia realistis sampai hewan bicara dan benda sehari hari. Versi pertamanya sendiri baru muncul bareng papernya pada 13 November 2026, jadi jarak ke 1.2 ini cuma sekitar enam minggu.

## Dua Bagian yang Berbagi Satu Garis Waktu

Di balik layar, Duo membagi pekerjaannya ke dua modul bernama Intent dan Realization. Intent mengurus penalaran interaksi dan keputusan ikut bicara atau diam. Realization yang menggambar dan menyuarakan hasilnya. Token dari kedua modul itu disinkronkan di satu garis waktu bersama, dengan masker atensi khusus per potongan supaya tidak ada modul yang mengintip masukan dari masa depan.

Pembagian ini menjelaskan kenapa interupsinya bisa terasa alami. Keputusan berhenti bicara tidak menunggu kalimat selesai digambar, karena bagian yang memutuskan memang terpisah dari bagian yang merender. Repo resminya juga menyebut pelatihan distilasi rollout ganda buat mengurangi geseran distribusi di kedua modul, dengan melatih dari token Intent dan riwayat audio visual hasil buatan Realization sendiri. Buat lo yang membangun agen suara, pola pikirnya yang paling bisa dicuri dari rilis ini, bahkan kalau bobotnya sendiri tidak pernah lo sentuh.

## Delapan GPU Buat Profil yang Disediakan

Nah, ini bagian yang bikin lo berhenti ngayal soal menjalankannya di laptop. Profil streaming yang disediakan repo resminya meminta delapan GPU NVIDIA, dengan Intent dibagi ke empat GPU dan Realization ke delapan GPU. Syarat lainnya Linux, Python 3.12, driver NVIDIA yang cocok, CUDA toolkit, compiler C dan C++, plus FFmpeg. Demo bawaannya juga cuma mendukung satu sesi aktif per replica secara default, dan repo resminya mengingatkan supaya aksesnya dibatasi ke pengguna tepercaya karena rekaman dan preferensi bersama bisa diakses lewat gateway.

Ukuran unduhannya ikut bikin mikir dua kali. Dua liputan independen yang menjumlahkan ukuran file di Hugging Face sama sama sampai di angka sekitar 154,06 GB buat bundle base lengkap. Varian distilled yang kelihatan kecil itu sebenarnya cuma lapisan di atasnya, jadi lo tetap butuh bundle base di disk yang sama. Bandingkan dengan [model AI yang jalan di laptop sendiri pakai Ollama](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/), Duo ini memang bukan kelas perangkat rumahan.

| Varian | Langkah sampling | Catatan resmi |
| --- | --- | --- |
| Causal base | 50 | Bundle lengkap berisi Realization, Intent, codec, pengenal suara, dan forced aligner |
| Distilled | 4 | Format BF16, tetap butuh bundle base |
| Quantized | 4 | Format FP8 dari versi distilled |

Perintah unduh resminya sendiri sebenarnya pendek. Yang berat itu semua yang terjadi sesudahnya.

```bash
hf download inclusionAI/Duo-1.2-causal-base --local-dir models/Duo-1.2-causal-base
hf download inclusionAI/Duo-1.2-distill --local-dir models/Duo-1.2-distill
```

## Lisensi Kodenya Longgar, Lisensi Bobotnya Punya Peta

Bagian ini yang paling gampang bikin orang salah baca. Repo GitHubnya memakai lisensi Apache 2.0, tapi itu buat kodenya. Kartu model resminya bilang bobot Duo diinisialisasi dari MiniMax H3 lalu dilatih oleh tim Duo, dan syarat yang berlaku ada di berkas LICENSE serta NOTICE yang ikut di paketnya.

Dua liputan independen yang membaca berkas lisensi itu sampai di kesimpulan yang sama. Wilayah yang dikecualikan adalah Uni Eropa, Inggris, Korea Selatan, dan Amerika Serikat. Di luar wilayah itu pemakaian komersial dimungkinkan dengan syarat, dan produk komersial dengan pendapatan di atas 20 juta dolar per tahun butuh izin tertulis lebih dulu dari MiniMax. Indonesia tidak ada di daftar pengecualian tersebut, tapi itu bukan nasihat hukum. Kalau lo mau memakai bobotnya buat produk beneran, baca teks lisensinya sendiri sampai habis.

Pola ini beda jauh dari rilis yang lisensinya bersih sejak awal, misalnya [MOBIUS-1 Flash yang bobotnya Apache 2.0](/artikel/mobius-1-flash-model-ai-9b-putuskan-tanpa-menulis/) kemarin. Di Duo, kata terbuka itu harus selalu ditempel pertanyaan lanjutan soal wilayah dan syarat komersialnya.

## Siapa yang Masuk Akal Menyentuh Ini Sekarang

Kalau lo peneliti atau tim produk yang sudah punya cluster GPU dan berada di luar empat wilayah terlarang tadi, Duo 1.2 layak dicoba sebagai bahan studi soal percakapan video full duplex. Kode streamingnya tersedia, bobotnya bisa diunduh, dan arsitekturnya didokumentasikan terbuka. Buat sekadar penasaran, jalur yang lebih masuk akal adalah membaca dokumentasinya dan menunggu demo publik yang tidak mengharuskan lo menyewa delapan GPU.

Ada satu alasan lagi buat tidak buru buru membangun integrasi besar di atasnya. Repo resminya sudah memberi sinyal Duo v2.0 sedang dalam perjalanan dengan interaksi berbasis event. Integrasi yang lo bangun hari ini bisa saja perlu dirombak begitu versi itu keluar. Sementara itu, kalau lo cuma mau mencoba model AI tanpa menyiapkan server sendiri, [Hugging Face Spaces](/artikel/hugging-face-spaces-coba-ribuan-model-ai-gratis/) tetap jalan pintas yang jauh lebih ringan.

Jadi Duo 1.2 ini kabar besar dengan pagar yang sama besarnya. Tiga jam video call AI itu lompatan yang nyata kalau klaimnya tahan diuji orang lain. Delapan GPU dan peta lisensinya yang menentukan siapa yang benar benar bisa ikut bermain.

## Sumber

- [Repo resmi inclusionAI Duo di GitHub](https://github.com/inclusionAI/Duo)
- [Kartu model resmi Duo 1.2 causal base di Hugging Face](https://huggingface.co/inclusionAI/Duo-1.2-causal-base)
- [Liputan Neural Brew soal lisensi Duo 1.2](https://neuralbrew.ai/en/articles/2026/12/ant-group-duo-1-2-real-time-video-open-weights-license-excludes-eu/)
- [Liputan OpenLux soal ukuran dan lisensi Duo 1.2](https://www.openlux.ai/ai-news/1193)
- [Liputan EngHyu soal bundle Duo 1.2](http://enghyu.com/en/ax/4698-duo-1-2-full-duplex-video-weights/)

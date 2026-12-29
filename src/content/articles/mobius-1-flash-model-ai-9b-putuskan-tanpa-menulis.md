---
title: "MOBIUS-1 Flash, Model AI 9B yang Memutuskan Tanpa Menulis"
seoTitle: "MOBIUS-1 Flash, Model AI 9B yang Memutuskan Tanpa Menulis"
seoDescription: "MOBIUS-1 Flash adalah model AI 9B Apache 2.0 yang menjawab pertanyaan terstruktur dengan angka keyakinan, bukan menulis esai. Ini batas klaimnya."
description: "MOBIUS-1 Flash adalah model AI 9B Apache 2.0 yang menjawab pertanyaan terstruktur dengan angka keyakinan, bukan menulis esai. Ini batas klaimnya."
category: berita
tags: ["mobius-1 flash", "vllm semantic router", "model ai 9b", "open weight", "apache 2.0"]
author: xdirga
publishedAt: 2026-12-29T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/mobius-1-flash-model-ai-9b-putuskan-tanpa-menulis.jpg
coverAlt: "Lingkaran cahaya magenta dan cyan yang berputar dua kali di atas latar teal gelap menuju satu titik keputusan, tanpa teks dan tanpa karakter"
---

Bayangkan tiket pelanggan masuk ke aplikasi lo. Pertanyaan yang benar benar perlu dijawab sebenarnya pendek saja. Ini urusan pengembalian atau tagihan. Pelanggannya kesal atau tidak. Ada tenggat yang disebut atau tidak. MOBIUS-1 Flash dibangun buat pertanyaan semacam itu, dan dia menolak pekerjaan yang biasanya lo minta ke model bahasa. Dia tidak menulis balasan panjang buat lo.

Model ini diterbitkan tim vLLM Semantic Router pada 28 Desember 2026. Ukurannya 9 miliar parameter, bobotnya terbuka di bawah lisensi Apache 2.0, dan masukan yang dia terima bisa berupa teks, gambar, video, atau PDF. Keluarannya jawaban terstruktur lengkap dengan angka yang menunjukkan seberapa yakin dia. Jadi gratis di sini berarti bobotnya bisa lo ambil di bawah lisensi itu, dan blog resminya juga menyebut API yang sudah hidup dengan kunci gratis. Kuota kunci gratis itu tidak disebut di halaman resminya, jadi jangan anggap angkanya tanpa batas.

## Baca Sekali, Jawab Berkali Kali

Cara berpikirnya beda dari chatbot yang lo kenal. Lo menyerahkan satu bahan, lalu menempelkan banyak pertanyaan sekaligus ke bahan yang sama. Bahan itu dibaca satu kali dan pembacaannya dipakai bersama oleh semua pertanyaan. Tim pembuatnya menyebut sampai 256 pertanyaan bisa berbagi satu pembacaan, sedangkan satu permintaan boleh membawa sampai 4.096 pertanyaan.

Ada sembilan jenis pertanyaan yang didukung. Intinya memilih satu opsi, menjawab ya atau tidak, memberi skor, mengambil nilai bidang, menandai potongan teks, memverifikasi dukungan sumber, menghubungkan dua nama, membuat kotak di gambar, dan melacak objek. Tiga yang pertama dikerjakan inti model, enam sisanya datang dari ekstensi yang menempel ke inti yang dibekukan. Pembuatnya bilang jawaban inti tetap sama persis mau ekstensinya lo pasang semua, sebagian, atau tidak sama sekali.

Contoh resmi dari kartu modelnya memakai keluhan barang rusak. Bentuk pertanyaannya kira kira seperti potongan ringkas di bawah ini, dan jawaban contohnya memilih tim pengembalian dengan keyakinan 0,987.

```json
{
  "team": "returns",
  "confidence": 0.987,
  "upset_probability": 0.975
}
```

Potongan itu gue ringkas dari contoh keluaran resmi mereka supaya lo bisa melihat bentuk akhirnya tanpa membaca seluruh skema. Pelajaran pentingnya ada di angka keyakinannya. Aplikasi lo bisa menetapkan ambang sendiri. Jawaban di atas ambang diteruskan otomatis, jawaban di bawah ambang dilempar ke manusia. Di situlah model keputusan seperti ini terasa masuk akal buat perangkat lunak, karena keraguannya ikut dilaporkan, bukan disembunyikan di balik kalimat yang terdengar pede.

## Kenapa Disebut Berputar

Nama arsitekturnya loop transformer, dan putarannya harfiah. Model ini punya 32 layer, tetapi 12 layer di tengah yang tersusun dalam tiga kelompok berisi empat layer dijalankan dua kali dengan bobot yang sama. Hasilnya pertanyaan lo melewati kedalaman 44 layer, padahal yang disimpan tetap 32 layer. Bobot yang diunduh dan yang tinggal di memori tidak ikut membengkak hanya karena komputasinya lebih dalam.

Analoginya membaca kontrak dua kali. Bacaan pertama memberi lo isi tiap klausul. Bacaan kedua membuat lo sadar klausul sembilan mengubah arti klausul dua. Kata katanya sama, pemahaman lo yang berubah. Analogi itu datang dari tulisan resmi pembuatnya sendiri, dan menurut gue itu cara paling jujur buat memahami triknya tanpa berpura pura jadi peneliti arsitektur.

## Angka Cepatnya Punya Syarat Perangkat Keras

Bagian ini yang paling gampang disalahbaca, jadi gue taruh tabelnya apa adanya. Semua latensi di bawah ini diukur pembuatnya pada teks sekitar 2.000 token, format FP8, di satu akselerator AMD Instinct MI325X. Itu perangkat keras kelas pusat data, bukan kartu grafis desktop di kamar lo.

| Jumlah pertanyaan | Latensi median laporan pembuat |
| --- | --- |
| 1 pertanyaan | 70 milidetik |
| 8 pertanyaan | 92 milidetik |
| 64 pertanyaan | 222 milidetik |
| 256 pertanyaan | 556 milidetik |
| 1.024 pertanyaan | 2,1 detik |

Pola tabelnya yang menarik, bukan cuma angka terkecilnya. Melompat dari satu pertanyaan ke 64 pertanyaan hanya menaikkan waktu dari 70 ke 222 milidetik karena bahannya tidak dibaca ulang dari nol tiap pertanyaan. Pembuatnya juga menyebut 4.096 pertanyaan dalam satu permintaan selesai dalam 8,3 detik pada lingkungan yang sama. Sekali lagi, itu lingkungan mereka, dengan perangkat mereka.

Soal muat di kartu rumahan, klaimnya perlu dipisah per format. Blog resmi bilang model beserta enam ekstensinya muat di kartu grafis 12 GB, dan konteks kalimat itu adalah build INT4 yang ukurannya 6,4 GiB. Kartu model format FP8 yang ukurannya 9,2 GiB menyebut kartu 16 GB dengan total 11,8 GiB bila semua ekstensi dimuat. Dua klaim itu tidak bertentangan, mereka cuma membicarakan format yang berbeda. Yang belum ada adalah pengukuran latensi INT4 di kartu desktop biasa, jadi jangan pindahkan angka 222 milidetik tadi ke PC lo.

## Skornya Tinggi, Wasitnya Masih Pembuatnya Sendiri

Di Decision Bench, build BF16 dilaporkan benar 93,1 persen atau 997 dari 1.071 soal, build FP8 sebesar 92,8 persen, dan build INT4 sebesar 92,3 persen. Pembuatnya terang terangan menulis bahwa itu hasil larian mereka sendiri memakai perkakas papan skornya. Kalibrasinya juga dilaporkan rapi. Rata rata dia mengaku yakin 92 persen dan ternyata benar 93 persen dari waktu, dengan galat kalibrasi yang diharapkan sebesar 0,02.

Ada pula angka 71,5 di Jev Decision Index yang merangkum 37 tolok ukur publik, dan itu pun larian mereka sendiri. Liputan independen yang gue baca mengingatkan belum ada hasil Decision Bench independen untuk Flash saat peluncuran. Jadi perlakukan semua skor di paragraf ini sebagai klaim pembuat yang menunggu reproduksi pihak ketiga, bukan peringkat final yang sudah dikunci wasit netral.

Kakaknya yang lebih besar, MOBIUS-1 berukuran 30B, tetap disebut yang terbesar dan terkuat di keluarganya. Flash diposisikan sebagai yang lo taruh di depan segalanya, menyaring dan memutuskan hal hal sempit sebelum model besar atau manusia turun tangan. Pembagian kerja itu nyambung dengan cara [vLLM menangani penyajian model](/artikel/vllm-0-36-0-rilis-1055-commit-qwen4-moe/) yang pernah gue bahas, karena keputusan kecil yang murah memang lebih enak diselesaikan sebelum permintaan mahal dimulai.

## Yang Belum Selesai Jangan Dianggap Sudah

Dukungan native di vLLM, SGLang, Ollama, llama.cpp, dan Transformers masih ditulis sebagai langkah berikutnya di kartu modelnya. Artinya hari ini jalur resminya adalah runtime Semantic Router mereka sendiri buat kecepatan yang dilaporkan, atau pemuatan lewat Transformers sesuai kartu model. Buat lo yang berharap tinggal menarik model ini seperti model lokal biasa di [Ollama buat menjalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/), harapannya perlu ditahan dulu sampai dukungan native itu benar benar mendarat.

Cara paling aman mencobanya tanpa memasang apa pun adalah lewat API berkunci gratis yang ditautkan blog resmi, atau melihat bobotnya di Hugging Face seperti lo biasa [mencoba model AI gratis dari browser lewat Hugging Face Spaces](/artikel/hugging-face-spaces-coba-ribuan-model-ai-gratis/). Uji dengan bahan lo sendiri yang jawabannya sudah lo ketahui. Siapkan sepuluh tiket lama, tanyakan tim tujuannya, lalu hitung berapa yang meleset dan apakah angka keyakinannya ikut turun saat dia meleset. Uji kecil seperti itu jauh lebih berguna daripada mengagumi 93,1 persen dari jauh.

Pada akhirnya MOBIUS-1 Flash menarik bukan karena dia bisa menulis lebih indah. Dia menarik karena dia berani tidak menulis sama sekali. Kalau perangkat lunak lo kebanyakan bertanya hal sempit dan butuh jawaban yang bisa langsung diproses mesin, model keputusan 9B berlisensi Apache 2.0 ini layak masuk daftar uji lo minggu ini, dengan catatan perangkat keras dan skornya tetap lo baca memakai syarat yang menyertainya.

## Sumber

- [Pengumuman resmi MOBIUS-1 Flash dari vLLM Semantic Router](https://vllm-sr.ai/blog/mobius-1-flash)
- [Kartu model resmi MOBIUS-1 Flash FP8 di Hugging Face](https://huggingface.co/vllm-sr/mobius-1-flash-FP8)
- [Liputan independen soal klaim kecepatan dan skornya](https://dev.to/paullovelace/mobius-1-flash-is-open-source-9b-decision-model-answers-64-questions-in-222ms-but-speed-was-timed-3heb)

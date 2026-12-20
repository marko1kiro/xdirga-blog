---
title: "Muse Glimmer 1.5 Rilis, Model AI 30B Open Weight Gratis dari Meta"
seoTitle: "Muse Glimmer 1.5 Rilis, Model AI 30B Open Weight Gratis dari Meta"
seoDescription: "Meta merilis Muse Glimmer 1.5, model 30B open weight lisensi Apache 2.0 yang jalan di satu GPU konsumen. Ini syarat memorinya dan cara menjalankannya."
description: "Meta merilis Muse Glimmer 1.5, model 30B open weight lisensi Apache 2.0 yang jalan di satu GPU konsumen. Ini syarat memorinya dan cara menjalankannya."
category: berita
tags: ["muse glimmer 1.5", "meta", "model ai", "open weight", "ai gratis", "gpu"]
author: xdirga
publishedAt: 2026-12-20T12:35:00+07:00
status: published
featured: false
trending: false
cover: /covers/muse-glimmer-1-5-model-ai-open-weight-gratis-meta.jpg
coverAlt: "Ilustrasi laptop berlayar kosong di samping kartu grafis dengan aliran cahaya magenta dan cyan dan kubus kaca melayang di meja teal gelap, tanpa teks dan tanpa karakter"
---

Model AI yang serius biasanya tinggal di server orang lain. Lo menyewa aksesnya per token, data lo ikut jalan ke sana, dan begitu internet putus selesai sudah. Meta baru saja melempar pengecualian yang cukup berani buat pola itu.

Namanya Muse Glimmer 1.5, diumumkan 18 Desember 2026 waktu Amerika dan masuk 19 Desember dini hari waktu Indonesia. Ini model 30 miliar parameter yang bobotnya dibuka penuh dengan lisensi Apache 2.0. Artinya lo boleh mengunduhnya gratis, menjalankannya di mesin sendiri, mengubahnya, bahkan memakainya buat produk komersial. Meta sendiri tidak menjual akses API buat model ini saat peluncuran menurut Artificial Analysis, jadi unduhannya memang produknya.

## Satu GPU Konsumen, Bukan Rak Server

Bagian yang bikin rilis ini layak dibaca bukan cuma lisensinya. Meta merancang Glimmer 1.5 buat jalan di Mac atau PC dengan satu GPU konsumen. Arsitekturnya sama dengan Glimmer 1.0, tetapi bobot dan encoder penglihatannya baru. Sekarang dia menerima masukan teks, gambar, dan video, lalu menjawab dalam teks. Audio belum didukung, jadi jangan berharap bisa ngobrol pakai suara langsung ke model ini.

Jendela konteksnya naik jauh ke 1.048.576 token. Buat gambaran kasar, itu ruang ingatan yang cukup buat menampung basis kode besar atau riwayat kerja agen yang panjang dalam satu sesi. Kalau lo belum kebayang kenapa angka konteks itu penting, artikel [token dan context window](/artikel/token-context-window-kenapa-chat-ai-tiba-tiba-lupa/) di blog ini membahasnya dari sisi pengalaman chat yang tiba tiba lupa.

Yang menentukan bisa atau tidaknya dia jalan di mesin lo adalah memorinya. Meta menyediakan dua versi 4 bit bernama INT4 dan NVFP4. Tabel resmi Meta menulis kebutuhan bobot plus cache konteks satu juta token di kisaran 22 GiB, dan RAM 32 GB disebut cukup buat konteks penuh itu. Angka tersebut belum termasuk buffer runtime sekitar 2,5 sampai 3,5 GiB, jadi jangan mepet mepet amat menghitungnya. GPU 24 GiB masih bisa ikut main, tetapi konteksnya turun ke 512K token kecuali encoder penglihatannya dipindah ke CPU.

| Versi 4 bit | Target perangkat | Memori bobot dan konteks 1M | Penurunan akurasi rata rata |
| --- | --- | --- | --- |
| INT4 | Apple Silicon, GPU NVIDIA sebelum Blackwell, GPU AMD dan Intel, CPU | Sekitar 22,1 GiB | 2,0 persen |
| NVFP4 | GPU NVIDIA Blackwell ke atas, contohnya seri RTX 50 | Sekitar 21,8 GiB | 1,3 persen |

Penurunan akurasi di tabel itu diukur Meta sebagai rata rata di 16 benchmark. Kecil, tetapi tetap ada. Jadi versi 4 bit ini kompromi yang masuk akal buat mesin rumahan, bukan sulap tanpa harga.

## Skornya Naik, Pengetahuannya Tetap Bolong

Di sinilah lo perlu membaca angka dengan kepala dingin. Artificial Analysis, lembaga benchmark independen, memberi Glimmer 1.5 skor 31 di Intelligence Index v5.1 mereka. Itu skor tertinggi di antara model open weight di bawah 40 miliar parameter yang mereka lacak, unggul tujuh poin dari Qwen4 35B A3B di angka 24. Blog Meta sendiri mengutip angka 34, tetapi itu dari versi indeks yang lebih lama, jadi dua angka itu jangan dicampur seolah satu papan yang sama.

Tabel Meta juga menunjukkan lompatan coding yang besar dari versi sebelumnya. DeepSWE v1.1 naik dari 4,4 ke 74,1 dan AutomationBench-AA dari 6,8 ke 65,0. Catatan pentingnya, perbandingan itu memakai pengaturan usaha penalaran xhigh buat versi 1.5 dan high buat versi 1.0. Settingnya tidak setara, jadi sebagian lompatan itu datang dari model yang dibiarkan berpikir lebih lama, bukan murni otaknya yang membaik.

Kelemahannya juga dicatat terang terangan. Artificial Analysis menyebut pengetahuan sebagai titik lemah utamanya. Akurasi di uji AA-Omniscience mereka cuma 21 persen dan model ini menolak menjawab 51 persen pertanyaan, dengan tingkat halusinasi 34 persen. Terjemahan bebasnya, Glimmer 1.5 ini dibangun buat kerja coding dan agen yang langkahnya bisa diverifikasi alat, bukan buat lo tanyai fakta umum lalu percaya begitu saja. Pengetahuan bawaannya juga berhenti di 28 Februari 2026 menurut kartu model resminya.

## Cara Menjalankannya di Mesin Lo

Meta merilis paket bernama muse-inference buat menjalankan model ini secara lokal. Dia membuka server HTTP di komputer lo sendiri lengkap dengan dukungan tool calling dan banyak sesi, jadi aplikasi AI yang sudah lo pakai bisa diarahkan ke sana. Tiga perintah resminya begini.

```bash
uv pip install muse-inference
muse-inference pull glimmer_1_5
muse-inference serve
```

Selain jalur itu, bobotnya tersedia di dev.meta.ai dan Hugging Face dalam versi presisi penuh plus dua versi 4 bit tadi. Meta menyebut dukungan llama.cpp dan ExecuTorch, serta penyajian skala besar lewat vLLM dan SGLang. Buat lo yang baru mulai main model lokal dan perangkatnya belum sekelas GPU 24 GiB, panduan [Ollama buat menjalankan AI gratis di laptop](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) lebih realistis sebagai pintu masuk. Glimmer 1.5 ini kelasnya di atas itu, dia mengincar mesin yang memang sudah punya GPU lumayan atau Mac dengan memori besar.

Satu hal yang wajib lo ingat sebelum mengunduh. Kartu model resminya menulis model ini tidak ditujukan buat pengguna di bawah 18 tahun, dan karena bobotnya terbuka, pengaman bawaannya bisa dilemahkan atau dicabut lewat fine tuning. Itu konsekuensi wajar dari open weight. Kebebasannya nyata, tanggung jawabnya juga pindah ke tangan lo.

Jadi nilai rilis ini bukan sekadar model gratis satu lagi. Meta menaruh model agen 30 miliar parameter yang bisa lo miliki sepenuhnya di meja sendiri, lengkap dengan konteks sejuta token, tanpa tagihan per token dan tanpa data keluar rumah. Syaratnya cuma satu dan tidak murah, mesin lo harus sanggup menampungnya. Kalau GPU lo sudah 24 GiB ke atas, ini salah satu unduhan paling masuk akal minggu ini. Kalau belum, simpan dulu namanya, karena arah model lokal jelas sedang bergerak ke sana.

## Sumber

- [Meta Research, Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5)
- [Meta, dokumentasi Muse Glimmer](https://dev.meta.ai/docs/muse-glimmer)
- [Meta, kartu model Muse-Glimmer-1.5-30B di Hugging Face](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Artificial Analysis, Muse Glimmer 1.5](https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5)

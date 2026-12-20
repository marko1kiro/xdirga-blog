---
title: "INTELLECT-4 Gratis di OpenRouter, Model 284B Lisensi MIT"
seoTitle: "INTELLECT-4 Gratis di OpenRouter, Model 284B Lisensi MIT"
seoDescription: "INTELLECT-4 gratis di OpenRouter, model 284B lisensi MIT berkonteks 1 juta token. Tier gratisnya mengumpulkan jejak kerja lo, ini cara aman mencobanya."
description: "INTELLECT-4 gratis di OpenRouter, model 284B lisensi MIT berkonteks 1 juta token. Tier gratisnya mengumpulkan jejak kerja lo, ini cara aman mencobanya."
category: berita
tags: ["intellect-4", "prime intellect", "openrouter", "model ai", "ai gratis", "lisensi mit"]
author: xdirga
publishedAt: 2026-12-20T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/intellect-4-gratis-openrouter-model-284b-lisensi-mit.jpg
coverAlt: "Ilustrasi laptop berlayar jaringan cahaya magenta dan cyan dengan kubus kaca melayang yang saling terhubung di meja teal gelap, tanpa teks dan tanpa karakter"
---

Gratisnya nyata. Bayarnya juga nyata, cuma mata uangnya bukan duit. INTELLECT-4, model baru Prime Intellect yang dirilis 18 Desember 2026, sekarang bisa lo pakai tanpa bayar lewat OpenRouter dan Prime Agent. Sebagai gantinya, jejak kerja lo di tier gratis dikumpulkan buat melatih versi berikutnya. Itu bukan gue yang ngarang, itu pengakuan Prime Intellect sendiri yang dikutip dua media peluncuran.

Buat lo yang tiap hari berburu API AI gratis, ini tetap kabar besar. Modelnya bukan kelas mainan. Totalnya 284 miliar parameter dengan 13 miliar yang aktif tiap token, konteksnya 1 juta token, dan bobotnya dibuka di Hugging Face dengan lisensi MIT. Artinya lo boleh mengunduh, mengubah, dan memakainya buat produk komersial tanpa nego lisensi dulu.

## Kenapa Model Ini Beda dari Chatbot Biasa

INTELLECT-4 dilatih sebagai recursive language model, disingkat RLM. Cara kerjanya bukan sekadar menjawab lalu berhenti. Di dalam harness Prime Agent, dia menulis Python di kernel yang persisten, memanggil alat dari kode yang dia tulis sendiri, melempar subtugas ke subagen, dan memadatkan konteksnya sendiri supaya bisa terus kerja melewati batas jendela konteks. Jadi dia memang dirancang buat kerja agen yang panjang, bukan buat ngobrol santai.

Prime Intellect juga tidak cuma mengambil model orang lalu mengganti nama. Basisnya DeepSeek-V4-Flash, lalu seluruh post-training mereka kerjakan sendiri, dari pembuatan data, supervised fine-tuning, sampai reinforcement learning asinkron. Skala latihannya lumayan gila buat ukuran lab terbuka. RL-nya jalan 1.130 langkah selama 9,5 hari di 456 GPU B200 dengan lebih dari 5 juta rollout. Stack yang menghasilkan model ini, yaitu prime-rl, verifiers, dan Prime Agent, ikut dibuka sebagai open source. Jadi yang dirilis bukan cuma bobot, resepnya juga.

Ada batas yang perlu lo tahu dari awal. Model ini teks saja, tangkapan layar dan diagram tidak bisa dia baca. Dia juga tidak memakai template chat Jinja standar, melainkan renderer khusus dari Prime Intellect. Buat pemakaian lewat API itu tidak terasa, tetapi buat lo yang mau memasangnya sendiri, detail kecil ini menentukan hasil akhirnya nyambung atau berantakan.

## Gratisnya di Mana Saja, Bayarnya Apa

OpenRouter mendaftarkan INTELLECT-4 pada 19 Desember 2026 dalam dua varian. Varian berbayarnya berharga 0,10 dolar AS per 1 juta token input dan 0,40 dolar per 1 juta token output, dengan token cache yang dibaca ulang cuma 0,01 dolar per juta. Varian gratisnya memakai akhiran free pada nama modelnya dan harganya nol, dengan batas laju pemakaian seperti endpoint gratis OpenRouter pada umumnya. Keduanya melayani konteks sampai 1.048.576 token dan output sampai 131.072 token, dan saat peluncuran baru ada satu penyedia yang melayaninya, yaitu Prime Intellect sendiri. Kalau server mereka lagi penuh, belum ada jalur cadangan dari penyedia lain.

Bagian yang wajib lo baca sebelum asal colok adalah soal traces. Prime Intellect menyatakan tier gratis di Prime Agent mengumpulkan jejak interaksi buat menggerakkan Data Factory mereka, dan jejak itu akan membantu melatih INTELLECT-4.1. Pernyataan yang sama dikutip media peluncuran buat varian gratisnya. Terjemahan praktisnya sederhana. Kode publik dan eksperimen buangan silakan lewat jalur gratis. Repo pribadi, dokumen klien, dan apa pun yang kena NDA jangan pernah lewat sana. Kebiasaan memilah data sebelum dilempar ke layanan AI gratis itu juga yang dibahas artikel [aman pakai AI gratis tanpa mengupload data sensitif](/artikel/aman-pakai-ai-gratis-data-jangan-upload/) di blog ini.

## Hitung Sendiri Biaya Jalur Berbayarnya

Biar lo tidak menebak nebak, gue hitungkan dari harga resmi OpenRouter di atas. Misalkan satu giliran kerja agen lo menghabiskan 100 ribu token input dan 10 ribu token output. Tanpa cache, biayanya 0,014 dolar AS. Kalau 90 ribu token input itu konteks lama yang kena cache read, biayanya turun jadi sekitar 0,006 dolar. Angka ini hitungan gue dari tarif resminya, bukan janji tagihan, karena pemakaian nyata lo bisa jauh lebih boros kalau agennya muter muter.

| Skenario satu giliran agen | Asumsi token | Biaya |
| --- | --- | --- |
| Jalur gratis OpenRouter | 100 ribu input dan 10 ribu output | 0 dolar, jejak dikumpulkan |
| Jalur berbayar tanpa cache | 100 ribu input dan 10 ribu output | 0,014 dolar AS |
| Jalur berbayar dengan cache | 90 ribu input dari cache, 10 ribu input baru, 10 ribu output | Sekitar 0,006 dolar AS |

Pola harga segini bikin jalur berbayarnya masuk akal buat kerja yang tidak boleh bocor. Lo membayar receh buat menghindari pengumpulan jejak. Kalau lo memang lagi membandingkan model gratis lain di OpenRouter, artikel [Ling 3.2 Flash gratis di OpenRouter](/artikel/ling-3-2-flash-gratis-openrouter/) bisa jadi pembanding kelas harganya.

## Skornya Bagus, Cara Ngukurnya Perlu Dibaca

Di tabel resmi Prime Intellect, INTELLECT-4 mencatat 81,0 di Terminal-Bench 2.1, 74,5 di AutomationBench, dan 64,3 di APEX-Agents. Angka itu kelihatan meyakinkan sampai lo membaca catatan metodenya. INTELLECT-4 dievaluasi di harness RLM-nya sendiri, harness yang memang dia latih bareng, sementara model pembanding dijalankan di harness produksi masing masing seperti Claude Code dan Pi. Semua model memakai pengaturan penalaran tertinggi mereka, dan skor pembanding yang diambil adalah yang lebih tinggi antara laporan resmi mereka dan hasil uji Prime Intellect.

Itu bukan kecurangan, catatannya ditulis terang terangan. Tetapi itu juga berarti tabelnya bukan papan peringkat netral. Belum ada uji independen yang mengonfirmasi angka angka ini saat artikel ini ditulis. Jadi perlakukan skornya sebagai alasan buat mencoba di repo lo sendiri, bukan sebagai vonis final.

## Cara Nyoba Tanpa Nyetor Kode Pribadi

Jalur paling gampang adalah Prime Agent, harness yang memang direkomendasikan Prime Intellect buat model ini. Perintah resmi dari kartu modelnya begini.

```bash
curl -fsSL https://app.primeintellect.ai/prime-agent/install.sh | sh
prime-agent
```

Jalankan itu di folder proyek yang isinya aman buat dibagikan, misalnya repo publik atau folder latihan. Kalau lo sudah punya akun OpenRouter, varian gratisnya juga bisa langsung dipanggil dari alat yang biasa lo pakai, dengan catatan jejak yang sama. Buat kerja yang sensitif, pakai varian berbayarnya atau API Prime Inference mereka.

Menjalankannya sendiri di mesin lo adalah cerita lain. Contoh resmi vLLM dari kartu modelnya memakai tensor parallel 4, yang artinya kelasnya server multi GPU, bukan laptop rumahan. Lisensi MIT memang memberi lo kebebasan penuh, tetapi kebebasan itu baru terasa kalau perangkat lo sanggup menampung bobot 284 miliar parameter.

Jadi INTELLECT-4 ini paket yang jujur. Model agen kelas berat, lisensi paling bersih di kelasnya, harga API yang murah, dan tier gratis yang terang terangan menukar akses dengan jejak kerja lo. Buat eksperimen, itu tukar tambah yang masuk akal. Buat kode yang tidak boleh keluar rumah, bayar recehnya dan tidur nyenyak.

## Sumber

- [Prime Intellect, pengumuman resmi INTELLECT-4](https://www.primeintellect.ai/blog/intellect-4)
- [Kartu model resmi INTELLECT-4 di Hugging Face](https://huggingface.co/PrimeIntellect/INTELLECT-4)
- [Listing INTELLECT-4 di OpenRouter](https://openrouter.ai/prime-intellect/intellect-4)
- [Listing INTELLECT-4 gratis di OpenRouter](https://openrouter.ai/prime-intellect/intellect-4%3Afree)
- [i10X News, laporan peluncuran dan kutipan pernyataan tier gratis](https://i10x.ai/news/prime-intellect-intellect-4-284b-open-weights-openrouter-pricing)

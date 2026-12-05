---
title: "Qwen4-35B-A3B, Model Open-Weight Gratis Pertama Alibaba dengan Konteks 1 Juta Token"
seoTitle: "Qwen4-35B-A3B Gratis, Konteks 1 Juta Token"
seoDescription: "Qwen4-35B-A3B rilis 4 Desember 2026, model open-weight gratis Alibaba dengan konteks 1 juta token. Angka 3B aktifnya menipu, total bobotnya sekitar 56B."
description: "Qwen4-35B-A3B rilis 4 Desember 2026, model open-weight gratis Alibaba dengan konteks 1 juta token. Angka 3B aktifnya menipu, total bobotnya sekitar 56B."
category: berita
tags: ["Qwen4-35B-A3B", "Qwen", "Alibaba", "Model AI", "Open Weight", "Berita"]
author: xdirga
publishedAt: "2026-12-05T12:50:00+07:00"
status: published
featured: false
trending: false
cover: /covers/qwen4-35b-a3b-model-open-weight-gratis-alibaba.jpg
coverAlt: "Ilustrasi abstrak jaringan Mixture-of-Experts, simpul magenta bercahaya terhubung garis cyan di atas latar teal gelap"
---

Tiga miliar parameter aktif. Angka itu yang bikin Qwen4-35B-A3B kedengeran ringan banget buat model sebesar ini. Lo baca namanya, lo kira ini model kecil yang hemat, terus lo bayangin file kecil yang gampang diunduh dan jalan di mesin seadanya.

Kenyataannya beda. Di balik angka 3B itu ada total bobot sekitar 56B yang ikut keunduh, dan angka itu yang nentuin seberapa besar mesin yang lo butuhin. Model ini rilis 4 Desember 2026 dan langsung naik ke puncak Hacker News dengan sekitar 950 poin. Hype boleh rame, tapi angka di baliknya tetap harus lo cek satu per satu sebelum lo percaya.

## Angka 3B Itu Menipu, Ini Isi Sebenarnya

Qwen4-35B-A3B adalah model bahasa Mixture of Experts dengan 35B parameter total dan sekitar 3B parameter aktif per token. Itu angka dari model card resminya di Hugging Face. Blog peluncuran Hugging Face nulis angka yang sedikit beda, sekitar 3,8B aktif per token. Selisih ini soal pembulatan dan definisi, karena nama A3B sendiri pakai angka 3B, jadi lo akan nemu dua angka itu di sumber yang berbeda dan keduanya merujuk ke hal yang sama.

Arsitekturnya sendiri diisi 256 expert, dan tiap token cuma ngaktifin 8 expert routed ditambah 1 shared expert. Total layernya 40 dengan pola yang diulang sepuluh kali, tiga layer Gated DeltaNet menuju MoE lalu satu layer Qwen Sparse Attention menuju MoE. Gated DeltaNet ngelola memori berukuran tetap sambil baca tiap token, dan Qwen Sparse Attention yang ngatur bagian perhatiannya.

Terus kenapa total bobotnya bisa sekitar 56B padahal parameter utamanya 35B. Ada dua komponen tambahan di baliknya. Ada tabel embedding berbasis ngram per layer sekitar 20B sampai 20,5B dengan 10 juta bigram dan trigram di layer 2, plus kepala multi token prediction sebesar 2B. Kalau dijumlah, file bobot yang lo unduh itu sekitar 56B parameter, dan kebutuhan memori serta disk lo ngikutin angka itu, bukan angka 35B.

## Konteks Sejuta Token dan Input yang Bisa Lihat Video

Angka resminya 1.048.576 token buat context window native. Artificial Analysis mencatat 984 ribu token di FAQ mereka, tapi itu angka usable dari pengukuran mereka sendiri, jadi yang dipakai di sini tetap angka model card.

Model ini multimodal secara native. Inputnya bisa teks, gambar, dan video, sementara outputnya teks. Ada vision encoder di dalamnya, dan vision transformernya baca gambar jadi patch 16 kali 16 lalu gabung tiap grup 2 kali 2 patch jadi satu token visual. Buat video, prosesornya ngambil sampel 2 frame per detik.

Lisensinya Apache 2.0, jadi bobotnya boleh dipakai buat keperluan komersial. Ini juga yang bikin model ini beda dari kebanyakan rilis flagship yang cuma bisa diakses lewat API. Buat gambaran model open weight gratis lain, [Amazon Ergo](/artikel/amazon-ergo-model-ai-open-weights-gratis/) juga dirilis dengan bobot yang bisa diunduh.

## Dua Belas Skor dari Chart Resmi, Dibaca Apa Adanya

Skor di bawah ini diambil langsung dari chart benchmark di model card resmi Qwen, dan ini angka vendor, bukan hasil uji independen. Empat skor di antaranya dikutip dari Artificial Analysis, satu dari leaderboard Mercor, dan Work360 adalah benchmark internal Qwen sendiri buat ngukur kemampuan di alur kerja industri dan profesional.

| Benchmark | Qwen4-35B-A3B | Qwen3.8-Flash-Next | Qwen3.8-27B | Inkling2 Mini |
| --- | --- | --- | --- | --- |
| DeepSWE v1.1 | 61.8 | 58.7 | 42.2 | 48.2 |
| Terminal Bench 4.1 | 21.2 | 24.2 | 5.6 | 5.6 |
| FrontierCode-AA 2.0 | 16.1 | 27.1 | 14.9 | 15.1 |
| NL2Repo | 51.7 | 48.1 | 42.3 | 41.8 |
| Work360 | 42.9 | 43.7 | 37.1 | 30.4 |
| APEX Agents v1.1 | 59.0 | 61.0 | 47.5 | 50.9 |
| AA-Briefcase v1.1 (Elo) | 1486 | 1567 | 1391 | 1263 |
| AutomationBench-AA | 57.9 | 55.9 | 48.2 | 41.8 |
| HealthBench Professional | 47.4 | 34.8 | 29.8 | 45.7 |
| GPQA | 86.9 | 91.7 | 89.2 | 86.9 |
| Chartography | 27.8 | 24.6 | 27.8 | 22.1 |
| VideoIndex | 52.9 | 51.4 | 51.9 | 44.0 |

Hitungannya 6 lawan 6 lawan Qwen3.8-Flash-Next. Imbang, bukan dominasi. Satu catatan soal label. Chart resmi cuma nulis GPQA dengan skor 86,9, jadi artikel ini tidak nambahin embel embel di belakangnya.

## Skor Independennya 25, dan Itu Perlu Lo Tahu

Angka vendor di atas perlu pembanding, dan itu datang dari Artificial Analysis. Qwen4-35B-A3B dapat 25 di Intelligence Index v5.0.2. Menurut Artificial Analysis, itu skor tertinggi di kelas open weight di bawah 150B parameter, tapi tetap di bawah Qwen3.8-Flash-Next yang dapat 28 dan jauh di bawah Qwen4-Max yang dapat 43.

Pengukuran yang sama juga ngasih dua catatan yang jujur. Model ini butuh 15,2 menit per tugas Intelligence Index dan menghasilkan 175 juta token output, jauh di atas median 95,9 juta token buat model open weight seukuran ini. Jawabannya cenderung panjang dan prosesnya tidak cepat.

Soal harga, Artificial Analysis mencatat APInya dipatok 0,06 dolar per 1 juta token input dan 0,36 dolar per 1 juta token output, dengan biaya per tugas Intelligence Index 0,55 dolar. Harga ini dicatat berdasarkan API Alibaba, dan status live penuhnya masih ambigu karena halaman Artificial Analysis sendiri menulis No publicly available API di beberapa bagiannya. Jadi harga di sini lo baca sebagai harga menurut Artificial Analysis, bukan sebagai tanda APInya sudah live penuh sejak tanggal rilis.

## 35B-A3B vs Qwen4-Max, Jangan Sampai Ketukar

Ini bagian yang paling gampang bikin orang salah paham, karena keduanya sama sama seri Qwen4 dan model card bilang 35B-A3B memakai arsitektur dan teknik latih yang sama dengan Qwen4-Max. Bedanya ada di skala, ketersediaan bobot, dan harga.

| Aspek | Qwen4-35B-A3B | Qwen4-Max |
| --- | --- | --- |
| Bobot | Terbuka, lisensi Apache 2.0 | Proprietary, bobot tidak dirilis |
| Rilis | 4 Desember 2026 | 16 November 2026 |
| Skor Artificial Analysis | 25 | 43 |
| Harga input per 1 juta token | 0,06 dolar | 1,50 dolar |
| Harga output per 1 juta token | 0,36 dolar | 4,50 dolar |

Qwen4-Max adalah flagship seri Qwen4 yang dirancang buat aplikasi agen jangka panjang, dan cuma bisa diakses lewat API. Ukuran parameternya tidak diungkap Alibaba, jadi jangan percaya angka 2,4 triliun yang sempat beredar di beberapa media. Blog ini sudah punya artikel terpisah soal [Qwen4-Max](/artikel/qwen4-max/), dan artikel ini sengaja tidak mencampur keduanya.

## Cara Coba Qwen4-35B-A3B Sendiri

Bobotnya bisa diunduh langsung dari repo Hugging Face Qwen/Qwen4-35B-A3B, tanpa antrean akses, dan model ini juga terdaftar di ModelScope. Nama modelnya di Qwen Cloud adalah qwen4-35b-a3b.

Dukungan buat model ini datang sejak hari pertama rilis, dan itu mencakup transformers, llama.cpp dan Llama App, vLLM, SGLang, MLX, Inference Providers, dan Inference Endpoints. Model card juga nyebut [Ollama](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/), Unsloth, LiteRT-LM, dan TokenSpeed.

Checkpointnya tersedia dalam BF16, FP8, OMLX, dan GGUF terkuantisasi Q4_K_M, Q6_K, dan Q8_0 di repo GGUF resmi ggml-org/Qwen4-35B-A3B-GGUF. Menurut publikasi pihak ketiga, ukuran filenya sekitar 36 GB buat Q4_K_M, sekitar 51 GB buat Q6_K, sekitar 59,4 GB buat Q8_0, sekitar 60,2 GB buat FP8, dan sekitar 113,6 GB buat BF16. Angka ukuran file ini bukan angka resmi, jadi lo tetap cek halaman repo sebelum unduh.

Mode berpikirnya bisa diatur lewat reasoning_effort. Ada empat level, xhigh, high, low, dan off, dengan high sebagai default. Contoh pemakaian paling sederhana dari blog Hugging Face pakai pipeline image text to text seperti ini.

```python
from transformers import pipeline

pipe = pipeline(
    "image-text-to-text",
    model="Qwen/Qwen4-35B-A3B",
    processor="huggingface/Qwen4-35B-A3B-processor",
    device_map="auto",
)
```

## Cek Dulu Sebelum Unduh

Sebelum unduh apa pun, buka dulu repo Qwen/Qwen4-35B-A3B di Hugging Face dan cek ruang disk lo. Total bobotnya sekitar 56B, dan varian BF16nya sendiri sekitar 113,6 GB menurut publikasi pihak ketiga. Buat mulai ringan, GGUF Q4_K_M sekitar 36 GB cukup, jalanin lewat llama.cpp atau Ollama, dan biarin reasoning_effort di high yang memang sudah jadi default. Kalau lo butuh jawaban yang lebih cepat, turunin ke low. Habis itu bandingin hasil nyatanya sama kebutuhan lo. Kalau skor 25 di Intelligence Index ternyata kurang, baru lirik Qwen4-Max lewat API, dengan harga yang jauh lebih mahal. Intinya jangan buru buru percaya angka 3B di namanya. Cek dulu total bobotnya, baru putusin.

## Sumber

- [Hugging Face, Qwen4-35B-A3B Model Card, 4 Desember 2026](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Hugging Face Blog, Qwen4, 4 Desember 2026](https://huggingface.co/blog/qwen4)
- [Artificial Analysis, Qwen4 35B A3B](https://artificialanalysis.ai/models/qwen4-35b-a3b)
- [Artificial Analysis, Qwen4 Max](https://artificialanalysis.ai/models/qwen4-max)
- [The Decoder, Alibabas New Open Qwen Model Runs Tasks for 0.55, 4 Desember 2026](https://the-decoder.com/alibabas-new-open-qwen-model-runs-tasks-for-0-55-roughly-6x-cheaper-than-its-predecessor/)
- [The Context, Briefing, 5 Desember 2026](https://thecontext.dev/en/briefing/2026-12-05/)
- [AI Bacon, Qwen4-35B-A3B Open Weights, 4 Desember 2026](https://aibacon.net/posts/qwen4-35b-a3b-open-weights-3b-active-1m-context-apache-dec-4.html)
- [Eden AI, Qwen4-Max API Price Cut, 2026](https://www.edenai.co/post/qwen4-max-api-price-cut-no-open-weights)
- [AI Oriens, Qwen4-35B-A3B Official, 2026](https://ai-oriens.com/en/news/qwen4-35b-a3b-official/)
- [LLM.build, Qwen4-35B-A3B Sovereign Teardown, 2026](https://www.llm.build/research/qwen4-35b-a3b-sovereign-teardown)

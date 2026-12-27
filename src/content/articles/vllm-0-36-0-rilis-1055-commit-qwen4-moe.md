---
title: "vLLM 0.36.0 Rilis, 1.055 Commit dan Qwen4 MoE"
seoTitle: "vLLM 0.36.0 Rilis, 1.055 Commit dan Qwen4 MoE"
seoDescription: "vLLM 0.36.0 rilis 25 Desember 2026 dengan 1.055 commit dari 427 kontributor. Ada Qwen4 MoE lintas GPU, FlashAttention 4 di Hopper, dan endpoint Anthropic."
description: "vLLM 0.36.0 rilis 25 Desember 2026 dengan 1.055 commit dari 427 kontributor. Ada Qwen4 MoE lintas GPU, FlashAttention 4 di Hopper, dan endpoint Anthropic."
category: berita
tags: ["vllm", "qwen4 moe", "inferensi ai", "model open weight", "ai gratis"]
author: xdirga
publishedAt: 2026-12-27T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/vllm-0-36-0-rilis-1055-commit-qwen4-moe.jpg
coverAlt: "Koridor ruang server teal gelap dengan deretan rak kaca menyala magenta dan cyan dan aliran cahaya data melintas di tengahnya, tanpa teks dan tanpa karakter"
---

Server lo tidak butuh model baru tiap minggu. Yang dia butuhkan adalah mesin penyaji yang tidak rewel saat model baru itu datang. Di situlah vLLM 0.36.0 masuk, rilis mesin inferensi open source yang diterbitkan proyeknya pada 25 Desember 2026 dan isinya jauh dari sekadar tambal sulam.

Catatan rilis resminya menyebut 1.055 commit dari 427 kontributor, dan 107 di antaranya kontributor baru. Gue hitung sendiri, itu sekitar 25,1 persen dari seluruh kontributor rilis ini baru pertama kali ikut. Buat perangkat lunak infrastruktur, angka segitu menandakan dapurnya masih ramai, bukan proyek yang ditinggal pemiliknya.

## Model Baru yang Langsung Bisa Disajikan

Bagian yang paling terasa buat pemakai adalah daftar modelnya. Qwen4 MoE sekarang didukung di NVIDIA, AMD ROCm, dan Intel XPU sekaligus, lengkap dengan resep RedHat NVFP4 dan DGX Spark. Artinya model campuran ahli yang sama tidak lagi terkunci di satu merek GPU saja, dan lo yang kemarin membaca [Qwen4 35B A3B open weight dari Alibaba](/artikel/qwen4-35b-a3b-model-open-weight-gratis-alibaba/) punya jalur penyajian resmi yang lebih luas.

Daftarnya tidak berhenti di situ. Molmo3 multimodal masuk, Cohere Transcribe 2.0 buat transkripsi masuk, SigLIP2 NaFlex buat embedding masuk, Alpamayo 2 Edge masuk, dan Nemotron 3 Nano Omni bahkan didukung jalan di CPU. Polanya jelas, vLLM sedang mengejar semua bentuk model yang rilis belakangan ini, dari teks dan gambar sampai suara dan embedding, supaya satu mesin bisa melayani semuanya.

## Kecepatan yang Diklaim, dan Cara Membacanya

Di sisi NVIDIA, rilis ini membawa attention FP8 KV native di Hopper SM90 lewat FlashAttention 4. Cache KV itu ingatan kerja model saat menjawab, dan menyimpannya dalam format FP8 yang lebih ramping berarti lebih banyak konteks muat di memori GPU yang sama. Buat lo yang menyajikan model berkonteks panjang seperti [Ling-3.3-flash open weight 560B](/artikel/ling-3-3-flash-open-weight-560b-lisensi-mit/), ruang memori yang hemat itu bukan detail kecil.

Lalu ada Humming WNA16 yang menggantikan dekuantisasi per forward sekaligus membuang kernel lama gptq_gemm dan ExllamaLinearKernel. Klaim resmi proyeknya, throughput naik 1,1 sampai 3,4 kali. Baca angka itu dengan rem yang benar, karena liputan TSN soal rilis ini menegaskan angka kecepatannya adalah pengukuran proyek sendiri dan belum ada benchmark pihak ketiga independen yang dikutip. Rentang 1,1 sampai 3,4 juga lebar sekali, hasil di beban kerja lo bisa saja nempel di ujung bawahnya.

## Endpoint Anthropic di Frontend Rust

Perubahan yang diam diam penting ada di frontend Rust. Sekarang ada endpoint Anthropic /v1/messages dan /v1/messages/render, jadi aplikasi yang selama ini bicara memakai format pesan Anthropic bisa diarahkan ke server vLLM lo sendiri tanpa lapisan penerjemah tambahan. Buat tim yang mencampur model hosted dan model lokal, keseragaman format itu menghemat banyak kode lem.

Ini juga yang membedakan vLLM dari alat rumahan seperti yang dibahas di panduan [Ollama buat menjalankan AI gratis di laptop](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/). Ollama enak buat satu orang di satu laptop. vLLM memang dibangun buat melayani banyak permintaan sekaligus lewat API, dan rilis ini makin menegaskan posisi itu.

## Checklist Upgrade Versi Gue

Sebelum lo naik versi di server yang sedang melayani orang, cek empat hal ini dulu. Tabel ini gue susun dari bagian breaking changes catatan rilis resminya.

| Yang dicek | Kenapa penting |
| --- | --- |
| Layanan gRPC Render | Sudah dihapus dari frontend Rust, klien lama lo bisa putus |
| Kombinasi EPLB dan LoRA | Sekarang gagal cepat saat startup, bukan diam diam jalan |
| URL media yang tidak terjangkau | Mengembalikan HTTP 422 setelah retry, tangani di klien lo |
| Hopper SM90 dengan FP8 KV | Prefill pertama bisa kena kompilasi JIT satu kali, jangan kaget kalau lambat di awal |

Kalau empat itu aman, jalur pasangnya pendek. Paket PyPI untuk CUDA 13.2 dipasang lewat pip, dan image Docker defaultnya juga sudah diberi tag versi ini.

```bash
pip install vllm
docker pull vllm/vllm-openai:v0.36.0
```

Saran gue tetap sama seperti upgrade infrastruktur mana pun. Pasang dulu di mesin uji, jalankan model yang benar benar lo layani, bandingkan kecepatan dan keluaran jawabannya dengan versi lama, baru geser trafik pelan pelan. Rilis sebesar ini, seribu commit lebih, hampir pasti menyimpan satu dua perilaku yang berubah di sudut yang tidak lo duga.

## Jadi Ini Kabar Buat Siapa

Buat lo yang cuma memakai chatbot hosted, rilis ini tidak mengubah apa apa hari ini. Buat lo yang menyajikan model open weight sendiri, entah di server kantor atau GPU sewaan, ini kabar besar yang datang di hari libur. Model model raksasa yang rilis sepanjang Desember, dari [Hy4.1 Flash open weight](/artikel/hy4-1-flash-open-weight-220b-aktif-12b/) sampai [GLM-5.4 open weight](/artikel/glm-5-4-open-weight-780-gb-loop-transformer/), semuanya butuh mesin penyaji yang sanggup, dan vLLM baru saja memperbarui mesin itu di hampir semua lini sekaligus.

Yang perlu lo pegang cuma satu hal. Dukungan model di catatan rilis berarti jalurnya ada, bukan berarti perangkat lo otomatis sanggup. Bobot model raksasa tetap raksasa. vLLM 0.36.0 membuat penyajiannya lebih cepat dan lebih rapi, tapi urusan memori GPU tetap urusan lo.

## Sumber

- [Catatan rilis resmi vLLM v0.36.0 di GitHub](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)
- [Liputan TSN soal rilis vLLM v0.36.0](https://tsnmedia.org/vllm-v0-36-0-holiday-release/)
- [Liputan i10x soal vLLM v0.36.0 dan Qwen4 MoE](https://i10x.ai/news/vllm-v0-36-0-adds-qwen4-moe-humming-3-4x-speedup-rubin-sm107)

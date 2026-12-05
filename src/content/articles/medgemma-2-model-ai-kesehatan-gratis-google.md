---
title: "MedGemma 2, Model AI Kesehatan Gratis dari Google"
seoTitle: "MedGemma 2 Gratis, AI Kesehatan Google"
seoDescription: "MedGemma 2 rilis 3 Desember 2026. Model AI kesehatan open weight Google yang bisa baca rekam medis, jalan offline di HP, dan gratis diunduh dengan syarat."
description: "MedGemma 2 rilis 3 Desember 2026. Model AI kesehatan open weight Google yang bisa baca rekam medis, jalan offline di HP, dan gratis diunduh dengan syarat."
category: berita
tags: ["MedGemma 2", "Google", "Model AI", "AI Kesehatan", "Open Weight", "Gemma 4", "Berita"]
author: xdirga
publishedAt: "2026-12-05T17:12:00+07:00"
status: published
featured: false
trending: false
cover: /covers/medgemma-2-model-ai-kesehatan-gratis-google.jpg
coverAlt: "Ilustrasi abstrak stetoskop digital dan gelombang data medis, simpul magenta bercahaya terhubung garis cyan di atas latar teal gelap"
---

Google rilis MedGemma 2 tanggal 3 Desember 2026. Ini model AI kesehatan open weight pertama yang tidak berhenti di jawab pertanyaan medis. Model ini bisa buka rekam medis pasien, ngitung skor klinis pakai kode yang ditulisnya sendiri, dan nunjukin sumber jawaban yang dia pakai. Buat developer yang bangun aplikasi kesehatan, itu lompatan yang lumayan jauh dari MedGemma generasi sebelumnya.

Yang bikin rilis ini menarik buat lo bukan cuma ukurannya. Ada varian kecil yang jalan sepenuhnya offline di HP, jadi data pasien tidak perlu keluar dari gedung rumah sakit. Bobotnya gratis diunduh, tapi ada syarat lisensi yang wajib lo baca sebelum pakai. Artikel ini ngebahas apa yang berubah, berapa skornya, dan bagian mana yang masih harus lo uji sendiri.

## Yang Berubah dari MedGemma Lama

MedGemma pertama rilis tahun 2025 sebagai model fondasi yang hemat komputasi buat developer kesehatan di seluruh dunia. Dalam 18 bulan sejak itu, developer sudah mengunduh MedGemma lebih dari 10 juta kali dan membuat lebih dari 1.000 model turunan. Riset dasar di baliknya baru saja diterbitkan di Nature Medicine. Angka itu yang bikin Google lanjut ke generasi kedua.

Perubahan paling besar ada di cara modelnya bekerja. MedGemma 1 dan 1.5 itu model tanya jawab multimodal yang pasif. Lo kasih gambar atau pertanyaan, dia jawab, selesai. MedGemma 2 dibangun buat jadi otak penalaran di balik agen klinis. Model ini menggabungkan penalaran berantai dengan pemanggilan fungsi terstruktur, jadi dia bisa sadar saat informasinya kurang, manggil tool yang tepat, lalu menalar hasilnya selama satu atau beberapa putaran.

Bahasa sederhananya, model lama itu seperti ensiklopedia medis yang bisa lo tanya. Model baru ini lebih seperti asisten yang tahu kapan harus buka berkas pasien dulu sebelum jawab. Bedanya kelihatan kecil di atas kertas, tapi di alur kerja rumah sakit yang datanya tersebar di banyak sistem, beda itu yang menentukan apakah modelnya kepakai atau cuma jadi demo.

MedGemma 2 dibangun di atas Gemma 4, keluarga model open weight Google. Buat yang ngikutin rilis Google bulan lalu, [Gemini 4 Neon](/artikel/gemini-4-neon-model-baru-google/) itu model general dari keluarga Gemini, beda jalur dengan MedGemma yang memang khusus kesehatan. Google menegaskan tidak ada modifikasi arsitektur dasar Gemma 4 di sini. Yang berubah adalah post training dengan data medis, termasuk teks medis, pasangan tanya jawab medis, data rekam medis elektronik berbasis FHIR, gambar radiologi, histopatologi, dermatologi, oftalmologi, dokumen medis, dan buat varian 4B, audio medis.

## Tiga Pola Kerja yang Dijanjikan Google

Google menyebut tiga pola kerja konkret di pengumumannya. Ketiganya butuh pengawasan klinisi dan validasi developer, bukan jalan otomatis tanpa manusia.

| Pola kerja | Yang dilakukan model | Contoh nyata |
| --- | --- | --- |
| Akses rekam pasien | Bikin query FHIR dan SQL buat narik dan menalar riwayat pasien | Dokter minta ringkasan riwayat pasien dari beberapa kunjungan |
| Hitung skor klinis | Nulis kode Python buat ngitung skor dari panduan medis, dijalankan developer di sandbox sendiri | Hitung skor risiko dari panduan yang berlaku |
| Kutip panduan | Cari literatur medis seperti PubMed atau protokol rumah sakit, lalu kutip bagian sumbernya | Jawaban soal dosis disertai kutipan panduan |

Pola pertama yang paling terasa bedanya. FHIR itu bahasa digital universal buat rekam medis, dan MedGemma 2 bisa bikin query FHIR sendiri buat narik riwayat pasien. Pola kedua juga penting karena skor klinis itu soal hitungan, bukan hafalan. Model yang nulis kode buat ngitung, lalu kodenya dijalankan dan divalidasi di lingkungan aman, lebih bisa dipercaya daripada model yang langsung nyebut angka dari ingatannya. Pola ketiga soal kutipan. Jawaban yang disertai potongan sumber bisa dicek klinisi ke dokumen aslinya, dan itu satu satunya cara jawaban AI medis bisa diaudit.

## Dua Ukuran, Dua Tempat Kerja

MedGemma 2 datang dalam dua checkpoint. Pilihannya bukan soal mana yang lebih pintar secara mutlak, tapi soal di mana modelnya mau lo jalanin.

|  | MedGemma 2 26B MoE | MedGemma 2 E4B |
| --- | --- | --- |
| Total parameter | 25,2 miliar | Sekitar 8 miliar termasuk embeddings |
| Parameter aktif per token | 3,8 miliar | 4,5 miliar efektif |
| Arsitektur | Mixture of Experts, 8 dari 128 expert aktif | Dense |
| Konteks tervalidasi | 128 ribu token | 128 ribu token |
| Input | Teks dan gambar | Teks, gambar, dan audio |
| Memori inferensi 16 bit | Sekitar 58 GB | Sekitar 18 GB |
| Hardware | Satu GPU 80 GB ke atas, H100 atau A100 | Satu GPU 24 GB, L4 atau RTX 4090 |
| Varian hemat | Tidak ada | Build 4 bit sekitar 4 sampai 5 GB, target Pixel 11 Pro dan Galaxy S26 |
| Cocok buat | Server rumah sakit, private cloud, hosting lokal | HP, tablet, laptop, workstation offline |

Angka 26B di nama itu pembulatan. Model card menulis total 25,2 miliar parameter dengan 3,8 miliar aktif per token. Karena cuma sebagian expert yang nyala tiap token, model sebesar ini tetap bisa jalan di satu GPU 80 GB. Sementara E4B itu varian yang paling penting buat banyak tempat. Di 16 bit dia butuh sekitar 18 GB dan jalan di satu GPU 24 GB seperti RTX 4090. Di build 4 bit dia menyusut jadi sekitar 4 sampai 5 GB dan bisa jalan sepenuhnya offline di HP, jadi data pasien tidak pernah keluar dari gedung.

Satu catatan soal angka konteks. Arsitektur Gemma 4 26B mendukung sampai 256 ribu token, tapi checkpoint MedGemma 2 tervalidasi di 128 ribu token buat kedua ukuran. Kalau lo baca klaim 256 ribu di tempat lain, itu batas arsitektur, bukan kemampuan yang divalidasi di rilis ini.

## Skornya Naik, Tapi Baca Dulu yang Tidak Diukur

Google menerbitkan skor benchmark dari model card resminya. Semua angka di bawah ini datang dari Google sendiri, bukan dari uji independen. Baca sebagai kemampuan dasar, bukan bukti aman dipakai di pasien beneran.

Di MedAgentBench, benchmark yang mensimulasikan tugas multi langkah di rekam medis elektronik virtual berbasis FHIR, MedGemma 2 26B MoE mencetak success rate 86,3 persen, naik dari Gemma 4 26B yang 81,3 persen. Varian E4B mencetak 53,3 persen, naik dari Gemma 4 E4B yang 48,7 persen. Di AgentEHR, benchmark berbasis SQL, skor F1 E4B naik lebih dari 2,5 kali lipat dibanding Gemma 4 E4B. Di MedCalc-Bench, benchmark hitungan klinis, akurasi naik 56 persen relatif buat E4B dan 10 persen relatif buat 26B.

Buat pengetahuan medis murni, ada satu angka yang sering dikutip tapi gampang salah pasang. MedGemma 2 4B mencetak akurasi MedQA 82,3 persen, naik jauh dari MedGemma 1.5 4B yang 69,1 persen. Tapi model card hanya mengukur benchmark teks buat varian 4B. Tidak ada baris MedQA buat 26B di model card. Jadi kalau lo nemu artikel yang nempelin skor 82,3 persen ke varian 26B, itu salah pasang.

Ada dua lubang yang wajib lo tahu sebelum percaya penuh. Pertama, Google tidak mempublikasikan skor akurasi buat build 4 bit E4B yang jalan di HP. Yang dipublikasikan cuma ukuran kecepatan dan memori, dan Google menetapkan E4B 16 bit sebagai referensi buat build 4 bit. Tim yang makai versi kompres wajib menguji akurasinya sendiri terhadap referensi itu. Kedua, di sisi pencitraan, E4B malah kalah dari MedGemma 1.5 di empat dari enam tugas, termasuk MIMIC-CXR dan patologi. Model ini lebih kuat di penalaran dan pemakaian tool, bukan di semua tugas gambar.

## Coba Sendiri di Laptop Lo

MedGemma 2 tersedia di Hugging Face, LiteRT-LM, llama.cpp, Ollama, Unsloth, dan MLX, plus dukungan standar buat Transformers dan vLLM. Pelanggan Google Cloud bisa deploy lewat Model Garden di platform Gemini. Unduhan di Hugging Face itu gated, lo wajib menyetujui ketentuan dulu sebelum bisa unduh bobotnya.

Buat yang mau coba varian kecil lewat Transformers, contoh dari model card resminya seperti ini. Butuh Transformers versi 5.15.0 atau lebih baru supaya mode thinking dan tool calling jalan.

```python
pip install -U "transformers>=5.15.0" accelerate
```

```python
from transformers import pipeline
from PIL import Image
import requests

pipe = pipeline(
    "any-to-any",
    model="google/medgemma-2-E4B-it",
    device_map="auto",
    dtype="auto"
)

# Contoh gambar: foto rontgen dada CC0 via Wikimedia Commons
image_url = "https://storage.googleapis.com/hai-cd3-foundations-public-vault-entry/med_gemma/colab_example/cxr/chest_xray_pa_3-8-2010.png"
image = Image.open(requests.get(image_url, stream=True).raw)

messages = [
    {
        "role": "user",
        "content": [
            {"type": "image", "image": image},
            {"type": "text", "text": "Describe this X-ray"}
        ]
    }
]

output = pipe(text=messages, max_new_tokens=1024)
print(output[0]["generated_text"][-1]["content"])
```

Kode di atas contoh langsung dari model card, termasuk alamat gambar rontgen dadanya yang berlisensi CC0. Kalau lo lebih nyaman jalanin model open weight dari laptop tanpa nulis kode, [panduan Ollama](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) di blog ini ngebahas caranya, dan MedGemma 2 sudah didukung ekosistem Ollama sejak hari rilis.

## Gratis, Tapi Ada Syarat yang Wajib Lo Baca

Bagian ini yang paling sering hilang dari berita peluncuran, padahal ini yang nentuin apakah lo boleh pakai modelnya buat produk lo. Bobot MedGemma 2 tidak berada di bawah lisensi Apache 2.0 seperti Gemma 4. Bobotnya diatur Health AI Developer Foundations Terms of Use, disingkat HAI DEF, plus Prohibited Use Policy terpisah. Kode sumber pendampingnya memang Apache 2.0, tapi bobot modelnya tidak.

Artinya gratis di sini bukan bebas tanpa aturan. Ada batasan pemakaian di ketentuannya, termasuk larangan pemakaian yang bisa bikin Google diklasifikasikan sebagai produsen alat medis. Lo wajib baca ketentuannya sendiri di halaman Hugging Face sebelum unduh, apalagi kalau lo bangun produk komersial.

Disclaimer resmi Google juga tegas. Output model tidak dimaksudkan buat langsung menentukan diagnosis, keputusan manajemen pasien, rekomendasi perawatan, atau aplikasi praktik klinis langsung lainnya, termasuk aplikasi kesehatan mental dan perilaku. Skor benchmark yang dilaporkan menunjukkan kemampuan dasar dan tidak dimaksudkan sebagai bukti bahwa MedGemma aman dipakai di aplikasi medis mana pun. Semua output model harus dianggap awal dan butuh verifikasi independen, korelasi klinis, dan penyelidikan lebih lanjut.

Buat konteks, model open weight lain yang rilis minggu ini, [Qwen4-35B-A3B](/artikel/qwen4-35b-a3b-model-open-weight-gratis-alibaba/), memakai lisensi Apache 2.0 penuh. MedGemma 2 beda jalur. Gratisnya sama sama bisa diunduh tanpa bayar, tapi rambu pemakaiannya tidak sama.

## Dipakai Beneran di Tanzania dan India

Rilis ini bukan cuma angka benchmark. Google menyebut dua pemakaian nyata dari generasi pertama yang jadi alasan mereka lanjut. Di Tanzania, Jacaranda Health melakukan fine tune MedGemma buat platform kesehatan ibu mereka, PROMPTS, yang menjangkau penutur bahasa lokal. Lewat SMS dua arah, platform itu membiarkan ibu melaporkan gejala yang mengkhawatirkan lalu cepat menerima panduan dan perawatan yang disetujui perawat.

Di India, All India Institute of Medical Sciences di New Delhi mengadaptasi MedGemma dan model open weight Google lainnya buat membangun dan mengevaluasi aplikasi triase rawat jalan dan skrining dermatologi. Ini pemakaian di rumah sakit publik dengan volume pasien besar, bukan di lab demo.

Dua contoh ini juga nunjukin siapa target sebenarnya dari model ini. Bukan pasien yang mau tanya gejala ke chatbot, tapi developer dan institusi kesehatan yang mau bangun tool dengan pengawasan klinisi. Kalau lo ada di kelompok kedua, MedGemma 2 memang ditujukan buat lo. Kalau lo ada di kelompok pertama, model ini bukan buat lo.

## Mulai dari Cookbook, Bukan dari Pasien

Langkah paling masuk akal buat mulai adalah buka HAI DEF Cookbook yang dirilis Google bareng model ini. Cookbook itu kumpulan contoh kode di GitHub yang nunjukin pola arsitektur umum, dari query FHIR sampai grounding jawaban dengan kutipan. Pelajari polanya, jalanin E4B di laptop atau HP lo, dan uji di data sintetis dulu sebelum sentuh data pasien beneran.

Kalau lo developer kesehatan, unduh E4B dari Hugging Face, setujui ketentuannya, dan coba build 4 bit di perangkat lo. Kalau lo peneliti, bandingkan skor MedAgentBench di atas dengan kebutuhan lo sendiri, dan ingat lubang yang belum diukur tadi. Kalau lo cuma penasaran, tonton video pengenalannya di kanal Google for Developers dan baca posting Research Blog yang lebih teknis.

Yang jangan lo lakukan adalah pasang model ini sebagai penentu diagnosis. Google sudah menulis batasnya dengan jelas, dan batas itu bukan hiasan. Model kesehatan open weight yang bagus tetap butuh validasi, adaptasi, dan pengawasan manusia sebelum menyentuh keputusan soal pasien.

## Sumber

- [Google, Introducing MedGemma 2, 3 Desember 2026](https://blog.google/innovation-and-ai/technology/health/medgemma-2/)
- [Google Research, Introducing MedGemma 2, 3 Desember 2026](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers)
- [Hugging Face, google/medgemma-2-26B-A4B-it, model card](https://huggingface.co/google/medgemma-2-26B-A4B-it)
- [Hugging Face, google/medgemma-2-E4B-it, model card](https://huggingface.co/google/medgemma-2-E4B-it)
- [TechTimes, Google Releases MedGemma 2 Medical AI for Phones, 4 Desember 2026](https://www.techtimes.com/articles/332242/20261204/google-releases-medgemma-2-medical-ai-phones-publishing-no-accuracy-scores-offline-build.htm)

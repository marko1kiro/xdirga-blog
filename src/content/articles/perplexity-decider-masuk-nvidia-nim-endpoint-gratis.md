---
title: "Perplexity Decider Masuk NVIDIA NIM, Bisa Dicoba Gratis"
seoTitle: "Perplexity Decider Masuk NVIDIA NIM, Bisa Dicoba Gratis"
seoDescription: "Perplexity Decider mendarat di NVIDIA NIM pada 12 Desember 2026 dengan endpoint gratis. Model ini menjawab pakai probabilitas, bukan teks. Ini beda versinya."
description: "Perplexity Decider mendarat di NVIDIA NIM pada 12 Desember 2026 dengan endpoint gratis. Model ini menjawab pakai probabilitas, bukan teks. Ini beda versinya."
category: berita
tags: ["Perplexity Decider", "NVIDIA NIM", "model AI", "AI agent", "endpoint gratis", "klasifikasi"]
author: xdirga
publishedAt: 2026-12-12T17:10:00+07:00
status: published
featured: false
trending: false
cover: /covers/perplexity-decider-masuk-nvidia-nim-endpoint-gratis.jpg
coverAlt: "Ilustrasi timbangan keputusan abstrak magenta dan cyan dengan bola bola probabilitas melayang di atas permukaan teal gelap, tanpa teks dan tanpa karakter"
---

Bayangkan lo punya antrean pesan pelanggan yang masuk tiap menit. Sebagian isinya keluhan, sebagian pertanyaan harga, sebagian lagi orang yang cuma mau tahu status pesanan. Selama ini keputusan kecil semacam itu biasanya lo serahkan ke model chat besar, lalu lo berharap format jawabannya konsisten supaya kode lo bisa membacanya. Perplexity Decider mengambil jalan yang sama sekali berbeda, dan pada 12 Desember 2026 model ini resmi mendarat di NVIDIA NIM sebagai model pertama Perplexity di platform itu.

Kabar baiknya buat lo yang penasaran, NVIDIA menyediakan endpoint gratis di build.nvidia.com buat mencobanya tanpa menyiapkan GPU sendiri. Kabar yang perlu lo catat sebelum terlalu semangat, versi yang jalan di endpoint gratis itu beda dengan versi container yang bisa lo unduh buat server sendiri. Dua hal itu yang akan kita bedah di artikel ini, plus hitungan kasar biayanya kalau lo mau memakainya serius.

## Model yang Menjawab Pakai Angka, Bukan Kalimat

Dokumentasi resmi Perplexity menjelaskan Decider dengan kalimat yang lugas. Model keputusan ini membaca teks dan gambar seperti model bahasa multimodal pada umumnya, tapi alih alih menulis teks, ia mengembalikan jawaban terstruktur beserta probabilitasnya. Ia tidak menulis balasan, tidak membuat kode, dan tidak menjelaskan alasannya. Penalaran bisnisnya tetap dikerjakan kode lo sendiri, memakai angka yang dikembalikan model.

Cara pakainya juga beda dari chatbot. Lo mengirim konten yang mau dinilai sebagai state, lalu melampirkan satu atau beberapa pertanyaan bernama. Model mengembalikan satu jawaban buat tiap pertanyaan. Jadi satu tiket pelanggan bisa lo tanyai tiga hal sekaligus dalam satu permintaan, misalnya apakah ini keluhan, masuk tim mana, dan seberapa parah nadanya.

Buat gambaran, contoh permintaan ke Decisions API Perplexity bentuknya kira kira seperti ini. Ini contoh yang gue susun dari skema resmi di dokumentasinya, bukan tangkapan layar.

```bash
curl https://api.perplexity.ai/v1/decisions \
  -H "Authorization: Bearer $PERPLEXITY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "pplx-decider-v1.3",
    "state": "Pesanan saya sudah tiga hari belum sampai, tolong cek sekarang",
    "questions": {
      "keluhan": { "type": "noul", "instructions": "Apakah pesan ini keluhan pelanggan?" },
      "tim": { "type": "choice", "instructions": "Tim mana yang harus menangani pesan ini?",
               "criteria": { "pengiriman": null, "pembayaran": null, "produk": null } }
    }
  }'
```

Jawaban yang balik bukan paragraf, melainkan probabilitas buat tiap pertanyaan. Kode lo yang memutuskan angka berapa yang cukup yakin buat jalan otomatis dan angka berapa yang harus mampir ke manusia dulu.

## Empat Jenis Pertanyaan yang Bisa Lo Ajukan

Versi terbaru Decider mendukung empat tipe pertanyaan, dan masing masing punya bentuk jawaban yang tetap.

| Tipe | Lo bertanya | Lo menerima |
| --- | --- | --- |
| noul | Pertanyaan ya atau tidak | Probabilitas jawaban ya, dari 0 sampai 1 |
| choice | Pilih satu dari opsi yang lo tentukan | Probabilitas tiap opsi plus yang paling mungkin |
| score | Nilai konten pakai rubrik bertingkat | Probabilitas tiap level plus skor harapannya |
| locate | Temukan teks yang cocok dengan deskripsi | Potongan teksnya beserta posisi dan skornya |

Tipe locate itu yang paling baru dan cuma ada di versi 1.3. Fungsinya mengekstrak potongan teks persis dari konten, misalnya alamat email atau nomor pesanan, lengkap dengan posisi karakternya. Tiga tipe lainnya sudah ada sejak versi sebelumnya.

Model utamanya bernama pplx-decider-v1.3 dengan ukuran 27 miliar parameter, dibangun di atas basis Qwen3.8-27B, dan bobotnya diterbitkan di Hugging Face dengan lisensi Apache 2.0. Ada juga versi Flash berukuran 4 miliar parameter buat keputusan bervolume tinggi dengan kriteria yang jelas, seperti routing dan penyaringan awal. Keduanya menerima teks dan gambar dengan jendela konteks 256K token. Kalau lo suka mencoba model terbuka lain secara gratis, jalur serupa pernah dibahas di [Hugging Face Spaces buat coba ribuan model AI gratis](/artikel/hugging-face-spaces-coba-ribuan-model-ai-gratis/).

## Gratis di NVIDIA, tapi Versinya Tidak Sama

Ini bagian yang paling gampang bikin lo kejebak. Endpoint gratis yang dihosting NVIDIA menjalankan versi 1.3 dengan ID model perplexity-ai/pplx-decider-v1.3. Container NIM yang lo unduh dari katalog NVIDIA buat dijalankan di infrastruktur sendiri masih versi 1.2 dengan ID perplexity-ai/pplx-decider-v1.2.

Dokumentasi resmi NVIDIA bahkan menulisnya terang terangan. Container itu hanya melayani v1.2, alias pplx-decider-latest di dalam container menunjuk ke v1.2 walaupun dokumentasi Perplexity sudah membahas v1.3, dan container tersebut tidak mendukung pertanyaan locate maupun web grounding. Jadi kalau lo menguji fitur locate di endpoint gratis lalu berencana pindah ke server sendiri, fitur itu belum tersedia di sana.

Ada jebakan kedua yang lebih halus. Perplexity mengingatkan probabilitas dari versi model yang berbeda bisa bergeser untuk permintaan yang sama persis. Ambang keputusan yang lo kalibrasi rapi di versi 1.3 perlu diuji ulang kalau yang jalan di produksi ternyata versi 1.2. Kunci nama versinya secara spesifik dan jangan mengandalkan alias.

Soal jalur komunikasinya, container NIM menyediakan rute POST /v1/decisions dan POST /v1/systemone, dan tidak menyediakan rute chat sama sekali. Klien chatbot lama lo tidak bisa langsung menembak model ini tanpa penyesuaian. Container itu menerima sampai 128 pertanyaan dalam satu permintaan, gambar hanya dibaca dari state dengan batas 8 gambar per permintaan, dan konteksnya bisa sampai 262.137 token.

Buat self hosting, profil GPU yang terverifikasi adalah kelas server seperti B200, GB200, H200, dan H20, dengan bobot modelnya saja sekitar 54 GB. Itu bukan kelas laptop kantor. Buat kebanyakan tim di Indonesia, jalur realistisnya endpoint gratis NVIDIA buat uji coba, lalu Decisions API Perplexity kalau mau lanjut. Self hosting baru masuk akal kalau lo memang sudah punya infrastruktur GPU dan alasan kepatuhan data yang kuat. Bandingkan dengan model chat lokal yang jauh lebih ringan di [Ollama buat jalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/).

## Hitungan Kasar Kalau Lo Mau Serius

Lewat Decisions API Perplexity, versi 1.3 dihargai 0,02 dolar per 1 juta token input dan token outputnya gratis, tanpa biaya per permintaan. Versi Flash separuhnya, 0,01 dolar per 1 juta token input. Web grounding, yaitu mode yang membuat API mencari dulu di web sebelum menjawab, dikenai tambahan 0,001 dolar per pencarian dan 0,0005 dolar per pengambilan halaman.

Biar kebayang, ini hitungan kasar gue sendiri dari tarif resmi itu. Anggap satu tiket pelanggan panjangnya 500 token. Seratus ribu tiket sebulan berarti 50 juta token input, dan biayanya sekitar 1 dolar sebulan di model utama. Angka sebenarnya tergantung panjang konten dan jumlah pertanyaan lo, tapi ordenya jelas jauh di bawah memakai model chat frontier buat pekerjaan klasifikasi yang sama.

Pola pakainya yang masuk akal buat agent juga sudah kebayang. Sebelum agent menghapus data, mengirim email, atau memanggil tool berisiko, Decider menilai apakah tindakan itu aman. Probabilitas tinggi boleh jalan otomatis, yang di tengah masuk antrean persetujuan manusia, yang rendah langsung diblokir. Batas angkanya lo tentukan sendiri dari biaya kesalahan di bisnis lo. Kalau lo sedang menyusun automasi semacam itu, fondasi alurnya pernah dibahas di [n8n self hosted buat automasi kerja gratis](/artikel/n8n-self-hosted-automasi-kerja-gratis-tanpa-batas-eksekusi/).

## Yang Perlu Lo Ingat Sebelum Mencoba

Decider bukan pengganti model chat dan memang bukan itu tujuannya. Ia tidak menulis balasan, ringkasan, atau kode. Tempatnya di lapisan kontrol, sementara model generatif tetap menangani penulisan dan percakapan. Kombinasi keduanya justru membuat agent lebih rapi dan lebih gampang diaudit, karena tiap keputusan kecil punya angka yang bisa lo catat dan periksa ulang.

Satu catatan jujur, sampai artikel ini ditulis belum ada angka latensi atau throughput resmi yang diterbitkan NVIDIA maupun Perplexity buat kedua jalur akses itu. Jadi jangan percaya klaim kecepatan dari pihak mana pun sebelum lo mengukurnya di beban lo sendiri.

Langkah paling waras buat memulai sederhana saja. Ambil satu keputusan kecil yang berulang di pekerjaan lo, siapkan contoh data berlabel dari kasus nyata, lalu jalankan di endpoint gratis dan bandingkan hasilnya dengan keputusan manusia. Kalau cocoknya tinggi, lo baru saja menemukan komponen keputusan yang murah dan terukur. Kalau hasilnya berantakan, lo belajar itu tanpa mengeluarkan uang sepeser pun, dan itu memang gunanya endpoint gratis.

## Sumber

- [Decisions API, dokumentasi resmi Perplexity](https://docs.perplexity.ai/docs/decisions/decisions)
- [Model Specific Deployment Considerations, dokumentasi resmi NVIDIA NIM](https://docs.nvidia.com/nim/large-language-models/get-started/advanced/model-specific-deployment-considerations)
- [Perplexity Drops Decider on NVIDIA NIM, AlphaSignal](https://alphasignal.ai/news/perplexity-drops-decider-on-nvidia-nim-to-power-ai-routing-and-safety-gates)
- [Perplexity Decider Masuk NVIDIA NIM, Komunitech](https://komunitech.com/blog/ai-agent/perplexity-decider-nvidia-nim-model-ai-pengambil-keputusan-2026/)

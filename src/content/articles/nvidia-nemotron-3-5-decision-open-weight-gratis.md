---
title: "NVIDIA Rilis Nemotron 3.5 Decision, Model 8B Open Weight Gratis"
seoTitle: "NVIDIA Rilis Nemotron 3.5 Decision, Model 8B Open Weight Gratis"
seoDescription: "Nemotron 3.5 Decision adalah model keputusan pertama NVIDIA. Open weight 8,49 miliar parameter, gratis diunduh, dan menjawab pakai probabilitas."
description: "Nemotron 3.5 Decision adalah model keputusan pertama NVIDIA. Open weight 8,49 miliar parameter, gratis diunduh, dan menjawab pakai probabilitas."
category: berita
tags: ["Nemotron 3.5 Decision", "NVIDIA", "Model Keputusan", "Open Weight", "Agen AI"]
author: xdirga
publishedAt: 2026-12-16T12:35:00+07:00
status: published
featured: false
trending: false
cover: /covers/nvidia-nemotron-3-5-decision-open-weight-gratis.jpg
coverAlt: "Ilustrasi chip prosesor di atas papan sirkuit teal gelap dengan jalur cahaya magenta dan cyan bercabang ke beberapa simpul keputusan, tanpa teks dan tanpa karakter"
---

Bayangin agen AI lo lagi kerja. Di tiap langkah dia berhenti buat mikir hal sepele. Alat mana yang dipakai. Permintaan ini aman atau tidak. Tiket ini mendesak atau bisa antre. Kalau semua pertanyaan kecil itu dilempar ke model bahasa besar yang menjawab pakai paragraf, agen lo jadi lambat dan mahal cuma buat urusan memilih.

Masalah itulah yang disasar NVIDIA lewat Nemotron 3.5 Decision yang dirilis 15 Desember 2026. Ini model keputusan pertama dari NVIDIA, ukurannya 8,49 miliar parameter, dan bobotnya dibuka buat diunduh gratis dari Hugging Face. Bedanya dengan chatbot biasa sederhana saja. Model ini tidak menulis apa pun. Dia membaca bukti, pertanyaan, dan daftar pilihan dari lo, lalu mengembalikan probabilitas buat tiap pilihan.

Kategori model keputusan ini ternyata lagi naik daun. NVIDIA mengutip data OpenRouter yang menyebut model keputusan sudah menembus lebih dari 20 persen seluruh permintaan di platform itu dari pertengahan September sampai akhir Oktober 2026, padahal kategorinya baru muncul pertengahan September. Blog ini juga pernah membahas gelombang yang sama lewat [model keputusan di GitHub Copilot](/artikel/github-copilot-decision-models-32-pertanyaan/) dan [Liquid AI D1.3 Ultra](/artikel/liquid-ai-d1-3-ultra-model-keputusan-teratas/). Bedanya, rilisan NVIDIA ini bobotnya terbuka dan bisa lo latih ulang pakai data lo sendiri.

## Tiga Bahan Masuk, Angka Keluar

Cara pakainya gampang dibayangkan pakai contoh tiket dukungan. Lo kirim isi tiketnya sebagai bukti, lalu lo tanya apakah tiket itu mendesak, dengan pilihan ya atau tidak. Model membaca semuanya sekaligus dan membalas angka probabilitas buat tiap pilihan, misalnya 0,98 buat ya dan 0,02 buat tidak, tanpa mengarang satu kalimat pun. Aplikasi lo tinggal membaca angka itu lalu memutuskan langkah berikutnya.

Pola yang sama berlaku buat pekerjaan lain yang pilihannya terbatas. Model ini bisa memilih model atau alat mana yang menangani permintaan, memeriksa aksi yang mau dijalankan agen sebelum benar benar jalan, memilah dokumen dan tiket dan peringatan, sampai menentukan kapan kasus harus naik ke model yang lebih besar atau ke manusia. Satu bacaan bisa memuat sampai 131.072 token, satu pertanyaan pilihan bisa punya sampai 256 kandidat jawaban, dan satu permintaan bisa membawa sampai 512 pertanyaan sekaligus menurut kartu model resminya.

Di balik layar, arsitekturnya memakai Transformer padat Ministral 3 dengan perhatian dua arah, dan proses latih lanjutannya memakai lebih dari 19 juta baris contoh keputusan. Angka itu penting karena model keputusan hidup dari contoh pilihan, bukan dari teks bebas. Semakin mirip contoh latihannya dengan pekerjaan lo, semakin masuk akal jawabannya.

## Mode Cepat atau Mode Akurat, Lo yang Pilih

Ada dua cara model ini membaca pertanyaan lo. Mode akurat adalah bawaan pabriknya. Bukti dibaca ulang bareng tiap pertanyaan, jadi model bisa menafsirkan bukti sesuai konteks pertanyaan yang sedang diajukan. Mode cepat membaca bukti sekali saja lalu menjawab semua pertanyaan dalam satu lintasan. Lebih hemat waktu dan komputasi, apalagi kalau pertanyaannya banyak dan buktinya sama.

Tapi NVIDIA sendiri ngasih catatan jujur soal mode cepat. Karena bukti tidak lagi memperhatikan pertanyaan, prediksi bisa berubah dan akurasi bisa turun tergantung tugasnya. Saran resminya juga jelas. Bandingkan kedua mode di beban kerja lo sendiri sebelum memutuskan mana yang dipakai produksi. Ini bukan detail kecil, karena angka benchmark yang dipamerkan nanti justru diukur di mode cepat.

## 18 Milidetik, Tapi Baca Kondisi Ukurnya

Di papan Decision Index milik Hugging Face, latensi median Nemotron 3.5 Decision sekitar 18 milidetik per keputusan di satu GPU NVIDIA RTX PRO 6000. NVIDIA menyebutnya yang terendah di antara model berukuran 5 sampai 10 miliar parameter. Model sekelasnya yang skornya lebih tinggi butuh waktu lebih lama, dan model yang lebih cepat dari dia ukurannya jauh lebih kecil dengan skor yang jauh lebih rendah.

Skornya sendiri tercatat 66 di Artificial Analysis Decision Index v2.1 dan 56,53 sebagai skor penuh Decision Index 0.4.1. Dua angka itu diukur pada checkpoint NVFP4 dalam mode throughput, alias mode cepat tadi. Skor itu bukan hasil checkpoint BF16 dan bukan hasil mode akurat. Jadi kalau lo membandingkannya dengan model keputusan lain, pastikan mode dan checkpointnya setara dulu, jangan cuma adu angka mentah.

Biar kebayang beda kecepatannya di dunia nyata, NVIDIA mengutip pengujian Thoughtworks buat asisten perbankan. Pemeriksaan keamanan yang sama dijalankan model keputusan ini dalam 0,48 detik per pesan, sedangkan model penalaran Nemotron 3.5 Lightning butuh 14,2 detik. Itu hampir 30 kali lebih cepat menurut hitungan blog ini dari dua angka resmi tersebut. Di pengujian yang sama dia menangkap 59 dari 66 upaya injeksi prompt tersembunyi dan 72 dari 72 pelanggan yang mengetik data sensitif. Ingat ya, itu hasil pengujian mitra yang dikutip NVIDIA, bukan uji blog ini.

Contoh lain datang dari SAP yang mengujinya di alur invoice ke pembayaran. Dengan aturan bisnis ditulis di prompt, model ini menjawab benar 98,7 persen dari 4.062 keputusan yang disisihkan buat pengujian. Docusign juga melaporkan latihan singkat LoRA menaikkan skor F1 klasifikasi dokumennya dari sekitar 66 persen jadi 82 persen. Polanya konsisten. Model ini paling terasa manfaatnya setelah dilatih ulang pakai contoh keputusan dari pekerjaan lo sendiri.

## Contoh Permintaan yang Bisa Lo Tiru

Format permintaannya mengikuti pola yang sama di semua runtime. Ada bukti di kolom state, ada daftar pertanyaan bernama, dan tiap pertanyaan punya tipe. Tipe noul buat pertanyaan ya atau tidak, tipe choice buat memilih dari kandidat, dan tipe score buat nilai rubrik berurutan. Contoh di bawah ini disusun blog ini mengikuti format resmi di kartu model NVIDIA, dengan tiket berbahasa Indonesia.

```json
{
  "model": "nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4",
  "state": "Layanan pembayaran mati total dan semua pengguna terdampak sejak pagi.",
  "questions": {
    "mendesak": {
      "type": "noul",
      "instructions": "Apakah tiket ini butuh perhatian mendesak?"
    },
    "tim": {
      "type": "choice",
      "instructions": "Tim mana yang harus menangani tiket ini?",
      "criteria": {
        "billing": "Permintaan invoice dan pembayaran",
        "operations": "Masalah ketersediaan layanan"
      }
    }
  }
}
```

Jawaban yang balik berupa JSON berisi pilihan terpilih beserta probabilitas tiap opsi, tanpa teks bebas dan tanpa streaming. Dari situ aplikasi lo yang pegang kendali. Probabilitas tinggi bisa langsung jalan, probabilitas tanggung bisa dilempar ke model besar, dan yang paling ragu bisa diserahkan ke manusia. Di situlah nilai model keputusan sebenarnya, dia jadi saringan murah di depan model mahal.

## Gratis Diunduh, Perangkat Kerasnya Tetap Bayar

Ada dua checkpoint yang dirilis. NVFP4 adalah yang direkomendasikan buat GPU Blackwell dengan bobot sekitar 7,09 GB, sedangkan BF16 disiapkan buat GPU Hopper dan buat keperluan latih ulang. Lisensinya OpenMDW versi 1.1 dan kartu modelnya menyatakan model ini siap dipakai buat keperluan komersial maupun nonkomersial. Lo bisa menjalankannya sendiri pakai vLLM, SGLang, atau llama.cpp, atau mencobanya lewat layanan hosted seperti OpenRouter dan BLACKBOX.AI yang disebut NVIDIA di halaman rilisnya.

Catatan jujurnya ada tiga. Pertama, jalan lokal tetap butuh GPU NVIDIA yang lo kendalikan, jadi gratis di sini artinya bobot dan lisensinya, bukan perangkat kerasnya. Kedua, NVIDIA menegaskan nilai confidence dari model ini bukan probabilitas kebenaran yang terkalibrasi, jadi angka 0,98 jangan dibaca sebagai jaminan 98 persen benar. Ketiga, penilaiannya boleh memberi makan guardrail yang sudah lo punya, tapi dia tidak menggantikan model keamanan khusus. Ambang batas dan keputusan izinkan, blokir, atau tinjau manusia tetap tanggung jawab aplikasi lo.

Buat lo yang lagi membangun agen, rilisan ini layak masuk daftar coba minggu ini. Unduh bobotnya, siapkan seratus contoh keputusan dari pekerjaan lo sendiri lengkap dengan jawaban benarnya, lalu ukur mode cepat dan mode akurat di data itu sebelum percaya angka benchmark siapa pun. Kalau saringannya bekerja, model besar lo cuma dipanggil buat kasus yang memang pantas, dan tagihan komputasi lo ikut turun.

## Sumber

- [Blog resmi NVIDIA, Nemotron 3.5 Decision Brings Fast, Accurate Decisions to AI Agents](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents)
- [Kartu model resmi NVIDIA di Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4)

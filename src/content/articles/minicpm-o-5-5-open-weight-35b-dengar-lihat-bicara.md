---
title: "MiniCPM-o 5.5 Dibuka, Model 35B yang Dengar Lihat dan Bicara Sekaligus"
seoTitle: "MiniCPM-o 5.5 Dibuka, Model 35B yang Dengar Lihat dan Bicara Sekaligus"
seoDescription: "Bobot MiniCPM-o 5.5 dirilis terbuka 29 Desember 2026 di bawah Apache 2.0. Model 35B ini mendengar, melihat, dan bicara sambil memanggil tool."
description: "Bobot MiniCPM-o 5.5 dirilis terbuka 29 Desember 2026 di bawah Apache 2.0. Model 35B ini mendengar, melihat, dan bicara sambil memanggil tool."
category: berita
tags: ["minicpm-o 5.5", "openbmb", "model ai 35b", "open weight", "apache 2.0"]
author: xdirga
publishedAt: 2026-12-30T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/minicpm-o-5-5-open-weight-35b-dengar-lihat-bicara.jpg
coverAlt: "Tiga aliran cahaya magenta cyan dan ungu berupa gelombang suara dan bingkai video yang menyatu menjadi satu cincin di atas latar teal gelap, tanpa teks dan tanpa karakter"
---

Cek dulu sisa ruang di disk lo sebelum semangat. Bobot penuh MiniCPM-o 5.5 ukurannya 71,9 GB, dan repo GGUF kalau lo unduh utuh bisa menyedot sekitar 130,9 GB karena isinya ikut membawa salinan 8 bit dan presisi penuh. Kabar baiknya, lo tidak wajib mengambil semuanya. Ada versi 4 bit lengkap dengan bagian suara yang ukurannya sekitar 24,7 GB, dan panduan pembuatnya menjalankannya di Mac bermemori 32 GB.

Model ini dibuka OpenBMB pada 29 Desember 2026, enam hari sesudah versi API rilis pada 23 Desember 2026. Jadi yang berubah kemarin bukan modelnya, melainkan aksesnya. Kemarin lo cuma bisa memanggilnya lewat layanan mereka. Sekarang bobot dan kodenya bisa lo unduh di bawah lisensi Apache 2.0, termasuk buat pemakaian komersial. Gratis di sini artinya lisensinya longgar, bukan berarti menjalankannya tanpa biaya perangkat.

## Ngobrol Tanpa Gantian, Itu Jualan Utamanya

Asisten suara biasa bekerja gantian. Lo bicara, dia diam mendengar, lalu dia menjawab sementara lo diam. MiniCPM-o 5.5 dirancang buat memotong pola itu. Menurut kartu model resminya, dia terus memproses aliran video dan audio yang sedang berjalan sambil bicara, bernalar, dan menjalankan aksi. Lo menyela di tengah kalimat pun dia diklaim bisa menyesuaikan, bukan memaksa menyelesaikan ucapannya dulu.

Bagian yang bikin ini beda dari sekadar chatbot bersuara adalah tool calling yang menyatu di aliran yang sama. Sambil mengobrol, model bisa memanggil tool, misalnya mengecek sesuatu di aplikasi lo, lalu tetap melihat dan mendengar selama tool itu bekerja. Pembuatnya menyebut susunan ini OmniAgent-Flow, dengan persepsi, ucapan, penalaran, dan eksekusi tool yang disisipkan bergantian dalam satu garis waktu. Buat lo sebagai pembaca, terjemahan sederhananya begini. Dia tidak berhenti jadi teman ngobrol hanya karena sedang menunggu hasil kerja tool.

Kalau lo mengikuti artikel [Duo 1.2 soal video call AI tiga jam](/artikel/duo-1-2-video-call-ai-tiga-jam-delapan-gpu/) kemarin, arahnya mirip. Bedanya, Duo menuntut delapan GPU buat profil yang disediakan, sedangkan MiniCPM-o 5.5 menyediakan jalur kuantisasi yang jauh lebih masuk akal buat satu mesin. Perbandingan itu soal kebutuhan perangkat, bukan soal mana yang lebih pintar, karena belum ada uji independen yang mempertemukan keduanya.

## 35 Miliar Parameter, yang Kerja Sekitar 3 Miliar

Arsitekturnya MoE dengan label 35B-A3B. Angka pertama adalah total parameternya, sekitar 35 miliar. Angka kedua adalah yang aktif dipakai tiap token, sekitar 3 miliar. Jadi model ini besar di penyimpanan, tetapi yang benar benar bekerja pada satu saat hanya sebagian kecil dari isinya. Itu juga alasan kenapa ukuran unduhannya tetap raksasa walaupun hitungan aktifnya terdengar ringan. Semua ahli di dalam model tetap harus tinggal di disk dan siap dipanggil.

Format yang dirilis ada empat. BF16 adalah bobot presisi penuhnya. GGUF, GPTQ, dan AWQ adalah versi kuantisasi 4 bit yang jauh lebih ramping. Ada juga DSpark, model pendamping opsional buat mempercepat jawaban teks dan gambar, tetapi kartu modelnya tegas bilang mode duplex tidak didukung di situ. Jangan berharap DSpark membantu percakapan suara lo.

Tabel di bawah ini gue susun dari angka file yang dilaporkan OpenLux dan GPUJournal. Ukuran file bukan kebutuhan memori akhir, karena percakapan dan mesin penjalannya masih minta ruang tambahan di atasnya.

| Pilihan unduhan | Ukuran file | Gambaran perangkat | Yang lo dapat |
| --- | --- | --- | --- |
| BF16 presisi penuh | 71,9 GB | Kelas server, bukan PC rumahan | Semua kemampuan |
| GPTQ atau AWQ 4 bit | 24,14 GB | Kartu grafis besar dengan ruang sisa | Bergantung mesin penjalan |
| GGUF Q4_K_M lengkap | Sekitar 24,7 GB | Mac bermemori 32 GB ke atas | Suara dan video live |
| GGUF Q4_K_M visi saja | Sekitar 22,3 GB | Kartu 24 GB dengan konteks pendek | Teks dan gambar saja |

Perhatikan baris terakhir. Selisihnya cuma sekitar 2,4 GB dari versi lengkap, tetapi yang hilang adalah seluruh kemampuan bicaranya. Kalau tujuan lo memang mencoba percakapan live, menghemat 2,4 GB dengan membuang bagian audio adalah penghematan yang salah alamat.

## Perintah Unduh yang Tidak Menguras Disk

Peringatan paling praktis dari liputan OpenLux adalah soal perintah unduh di panduan resmi. Perintah itu mengambil seluruh repo GGUF, dan totalnya sekitar 130,9 GB. OpenLux menyusun perintah selektif dari daftar file repo supaya yang turun hanya set 4 bit beserta bagian audio, visi, dan suaranya. Mereka jujur bilang perintah ini belum mereka jalankan, jadi perlakukan sebagai titik awal yang masuk akal, bukan jaminan.

```bash
hf download openbmb/MiniCPM-o-5_5-gguf \
  --include "MiniCPM-o-5_5-Q4_K_M.gguf" "audio/*" "vision/*" "tts/*" "token2wav-gguf/*" \
  --local-dir ./models
```

Nama foldernya jangan lo ubah. Mesin penjalannya mencari file audio, visi, dan suara di samping file utama, jadi memindahkan isinya sesuka hati cuma akan membuat lo debugging hal yang tidak perlu. Dan sebelum unduhan 24,7 GB itu jalan, pastikan dulu mesin penjalan yang lo pilih memang mendukung suara live. OpenLux mencatat llama.cpp standar saat ini hanya mendukung bagian teks dan visi. Jalur buat Mac adalah llama.cpp-omni, varian terpisah yang panduannya diuji di M5 bermemori 32 GB. Salah pilih mesin artinya lo sudah unduh puluhan GB buat model yang tidak bisa bicara.

## Di Mac 32 GB, Tool Harus Mati Dulu

Ini bagian yang paling jujur dari panduan resminya, dan justru karena itu paling berguna. Percakapan suara biasa butuh sekitar 0,8 detik komputasi buat tiap detik audio, jadi dia masih bisa mengejar waktu nyata. Begitu tool calling dinyalakan, kebutuhannya naik ke sekitar 1,25 detik dan suaranya mulai tersendat. Panduan itu menyuruh pengguna 32 GB memulai halaman percakapan dengan opsi --disable-fc, yang mematikan tool.

Artinya fitur paling menarik dari model ini, yaitu ngobrol sambil memanggil tool, justru yang pertama harus dikorbankan di perangkat rumahan yang paling realistis. Itu bukan kegagalan, itu batas fisik yang diakui terang terangan. Tetapi lo perlu tahu sebelum membayangkan asisten pribadi di Mac lo yang mengecek pesanan sambil tetap mengobrol. Di kelas perangkat itu, pilihannya masih salah satu. Bicara lancar tanpa tool, atau tool menyala dengan suara yang patah patah.

Pola yang sama pernah gue bahas di artikel [MOBIUS-1 Flash soal model keputusan 9B](/artikel/mobius-1-flash-model-ai-9b-putuskan-tanpa-menulis/), angka kemampuan selalu datang dengan syarat perangkat. Di sini syaratnya bahkan ditulis sendiri oleh pembuatnya di panduan, jadi tidak ada alasan buat kaget belakangan.

## Angka iPad dan Skor yang Masih Klaim Pembuat

OpenBMB mengklaim teknik bernama Lookahead Expert Scheduling 2.0 memangkas pemakaian memori dari 42,4 GiB menjadi 7,58 GiB dan latensi keputusan P95 dari 2,28 detik menjadi 0,88 detik, dengan demonstrasi jalan real time di iPad M4. Angka itu menggiurkan, tetapi OpenLux mengingatkan satu hal penting. Panduan Mac yang memakai metode yang sama tetap menyarankan memori 32 GB. Jadi jangan jadikan angka iPad itu alasan membeli perangkat, karena jalur perangkat keras dan optimasinya belum tentu sama dengan yang akan lo jalankan di rumah.

Skor evaluasinya juga masih milik pembuatnya. Kartu model resmi mencantumkan 76,6 di Omni-StreamingEval, 86,4 di Full-Duplex-Bench v1.5, dan 60,0 di FDB v3. GPUJournal dan Open Model Weights sama sama menegaskan hasil itu belum direplikasi pihak independen. OpenLux bahkan mencatat tabelnya sempat berubah, skor FDB v1.5 yang mereka baca pagi harinya 88,3 lalu menjadi 86,4 tanpa penjelasan yang mereka temukan. Skor yang bisa berubah diam diam di hari rilis adalah skor yang sebaiknya lo baca sebagai klaim awal, bukan vonis akhir.

Satu batas lain yang perlu lo tahu sebagai pembaca Indonesia. OpenLux menemukan kartu modelnya hanya mencantumkan bahasa Inggris dan Mandarin, termasuk buat suara referensinya, dan mereka tidak menemukan klaim kualitas buat bahasa lain. Bukan berarti bahasa Indonesia pasti gagal total, tetapi belum ada bukti resminya. Kalau lo mau mencoba, uji dengan suara lo sendiri dan anggap hasilnya eksperimen.

## Jadi Lo Perlu Unduh Sekarang atau Menunggu

Kalau lo punya Mac bermemori 32 GB dan penasaran sama percakapan AI yang bisa disela, versi GGUF 4 bit lengkap adalah pintu masuk paling masuk akal, dengan catatan tool dimatikan dulu. Kalau lo cuma mau jawaban teks dan gambar, model sebesar ini berlebihan dan pilihan yang lebih kecil akan menghemat disk serta waktu lo. Buat gambaran model audio terbuka yang jauh lebih ringan, artikel [Zonos3 soal model audio open weight Apache 2.0](/artikel/zonos3-small-model-audio-open-weight-apache-2-0/) bisa jadi pembanding soal skala.

Yang membuat rilis ini layak dicatat bukan skornya, melainkan lisensinya. Model percakapan live yang mendengar, melihat, bicara, dan memanggil tool biasanya terkunci di balik API berbayar. Kemarin satu di antaranya dibuka dengan Apache 2.0, lengkap dengan format kuantisasi yang muat di satu mesin. Apakah dia benar benar sepintar klaimnya, itu pekerjaan rumah buat penguji independen minggu ini. Tugas lo cuma satu sebelum ikut mencoba. Pastikan disk lo sanggup, dan jangan unduh 130,9 GB hanya karena perintah bawaannya malas memilah.

## Sumber

- [Repo resmi OpenBMB MiniCPM-o di GitHub](https://github.com/OpenBMB/MiniCPM-o)
- [Kartu model resmi MiniCPM-o 5.5 di Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- [Liputan OpenLux soal ukuran unduhan dan batas Mac 32 GB](https://www.openlux.ai/ai-news/1206)
- [Liputan Open Model Weights soal rilis bobot terbuka](https://openmodelweights.com/news/minicpm-o-5-5-open-weights-full-duplex-20261229/)
- [Liputan GPUJournal soal format dan klaim skor](https://gpujournal.ai/story/openbmb-minicpm-o-5-5-open-weights-dec-29)

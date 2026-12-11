---
title: "Gemini Transcribe 1, Rekaman 8 Jam Jadi Teks Sekali Jalan"
seoTitle: "Gemini Transcribe 1, Transkripsi Audio 8 Jam"
seoDescription: "Google merilis Gemini Transcribe 1 dan Transcribe Live 1 pada 10 Desember 2026. Satu buat rekaman sampai 8 jam, satu buat suara langsung. Ini bedanya buat lo."
description: "Gemini Transcribe 1 bisa mengubah rekaman sampai 8 jam jadi teks dengan timestamp per kata, sementara Transcribe Live 1 menangani suara langsung. Google mengumumkan keduanya pada 10 Desember 2026 dan memasangnya juga ke caption otomatis YouTube."
category: berita
tags: ["Gemini Transcribe 1", "Google", "Transkripsi AI", "Caption YouTube", "Berita"]
author: xdirga
publishedAt: 2026-12-11T17:10:00+07:00
status: published
featured: false
trending: false
cover: /covers/gemini-transcribe-1-rekaman-8-jam-jadi-teks.jpg
coverAlt: "Ilustrasi abstrak gelombang suara magenta dan cyan berubah menjadi baris teks di atas latar teal gelap, tanpa teks terbaca dan tanpa karakter"
---

Delapan jam. Itu panjang rekaman yang sekarang bisa lo serahkan ke Gemini Transcribe 1 dalam satu permintaan, tanpa memotongnya jadi potongan kecil dulu. Google mengumumkan model ini bersama saudaranya, Gemini Transcribe Live 1, pada 10 Desember 2026. Keduanya menggantikan lini transkripsi Gemini 3.5 sebelumnya dan memakai skema nama baru di keluarga Gemini Audio.

Buat lo yang bukan developer, kabar yang paling terasa justru bukan angka delapan jam itu. Google bilang kedua model ini sudah tersedia di aplikasi Gemini dan dipakai buat caption otomatis di semua video YouTube, termasuk Shorts. Jadi perubahan ini menyentuh video yang lo tonton tiap hari, bukan cuma pipeline perusahaan.

## Dua Model, Dua Pekerjaan yang Berbeda

Kesalahan paling gampang adalah menganggap keduanya versi cepat dan versi lambat dari alat yang sama. Bukan. Google membagi pekerjaannya berdasarkan bentuk audionya.

| Hal | Gemini Transcribe 1 | Gemini Transcribe Live 1 |
| --- | --- | --- |
| Bentuk audio | Rekaman yang sudah jadi | Suara yang sedang berjalan |
| Batas yang diumumkan | Sampai 8 jam sekali proses | Streaming waktu nyata |
| Bahasa | 93 bahasa | 88 bahasa |
| Kekuatan utama | Timestamp per kata dan pemisahan pembicara | Jawaban pendek, suara bising, dan rangkaian huruf angka |
| Contoh pakai | Podcast, kuliah, rapat panjang, wawancara | Agen suara dan panggilan telepon langsung |

Versi Live memang dibuat buat percakapan yang tidak bisa menunggu. Google menyebutnya kuat buat jawaban pendek yang berisik dan buat alfanumerik, misalnya kode akun yang dieja lewat telepon. Ia juga mendukung audio telepon 8kHz yang kualitasnya jauh di bawah rekaman studio. Di benchmark Voice Arena, Google melaporkan model Live ini peringkat pertama buat streaming, baik dari tingkat kesalahan kata maupun ketepatan entitas.

Versi batch kebalikannya. Ia tidak mengejar detik, ia mengejar kerapian hasil akhir. Timestamp per kata bikin lo bisa menyelaraskan teks dengan momen persis di rekaman, dan itu bahan baku buat subtitle yang rapi. Google juga bilang proses rekaman lamanya sekitar 30 persen lebih cepat dibanding Gemini 3.5 Transcribe.

## Angka Kesalahan yang Perlu Lo Baca Pelan Pelan

Google mengutip Artificial Analysis buat dua angka ini. Gemini Transcribe Live 1 mencapai tingkat kesalahan kata streaming 2,6 persen. Gemini Transcribe 1 mencapai 2,2 persen buat audio rekaman, turun dari 2,6 persen di pendahulunya.

Artinya secara kasar, dari seribu kata yang diucapkan, sekitar dua puluh dua kata masih bisa salah dengar di kondisi benchmark. Itu sudah bagus buat draf kerja, tapi belum alasan buat berhenti memeriksa. Nama orang, istilah teknis, dan angka tetap bagian yang paling layak lo cek manual sebelum teksnya lo kirim ke orang lain. Kalau lo selama ini memakai jalur offline, bandingkan juga dengan panduan [transkripsi rekaman pakai Whisper](/artikel/transkripsi-rekaman-jadi-teks-gratis-pakai-whisper/) yang sudah pernah dibahas di blog ini.

## Seribu Istilah yang Bisa Lo Titipkan

Fitur yang menurut gue paling berguna buat kerja nyata adalah kosakata custom sampai 1.000 istilah dalam satu permintaan. Lo memberi daftar kata yang memang akan muncul, lalu model dibiasakan buat mengejanya dengan benar saat kata itu terdengar, dan tidak memunculkannya saat kata itu tidak diucapkan.

Bayangkan lo mentranskrip rapat yang penuh nama produk dan singkatan kantor. Daftar titipan lo bisa sesederhana contoh buatan di bawah ini.

```text
LIHATMEJA
CKRBUL
CKRTHA
QRIS
soundboard
```

Contoh itu ilustrasi dari gue, bukan keluaran model. Poinnya, istilah yang biasanya jadi korban salah dengar justru bisa lo kunci ejaannya dari awal. Google memberi contoh bidang keuangan, hukum, dan dukungan pelanggan, tempat satu istilah yang salah eja bisa mengubah arti catatan. Buat kreator, daftar yang sama bisa berisi nama channel, nama tamu, dan istilah khas topik lo.

## Batas yang Google Sendiri Akui

Ada satu batas yang gampang terlewat kalau lo cuma baca judul pengumumannya. Pemisahan sampai 8 pembicara hanya berlaku buat rekaman di bawah 15 menit. Jadi rekaman delapan jam tetap bisa ditranskrip, tapi jangan berharap label pembicaranya serapi rekaman pendek.

Model card resmi Google juga mengingatkan bahwa model ini masih bisa tidak akurat atau berhalusinasi, dan rekaman yang lebih panjang bisa mengalami pemotongan, pembicara yang terpecah berlebihan, atau timestamp yang bergeser. Itu pengakuan yang sehat. Transkrip dari AI tetap draf, bukan dokumen final, apalagi kalau isinya mau lo pakai buat keputusan penting.

## Soal Harga dan Jalur Mencobanya

Developer bisa mengakses keduanya lewat Gemini API dan Google AI Studio, sementara perusahaan diarahkan ke Gemini for business. Buat pengguna biasa, jalurnya aplikasi Gemini dan caption otomatis YouTube, dan Google bilang dukungan Chrome serta Google Antigravity sedang menyusul.

Soal tarif API, The Decoder melaporkan Gemini Transcribe 1 di 3,20 dolar AS per 1.000 menit dan versi Live di 6,40 dolar AS per 1.000 menit. TestingCatalog menulis halaman harga Google mencantumkan tier gratis dengan perkiraan pemakaian berbayar sekitar 0,19 dolar AS per jam buat versi batch dan 0,38 dolar AS per jam buat versi Live. Dua angka itu konsisten satu sama lain, tapi besaran kuota gratisnya tidak gue tulis di sini karena belum terverifikasi dari halaman resmi yang gue buka. Cek halaman harga saat lo mau memakai API-nya, karena tarif layanan seperti ini gampang berubah.

Kalau kebutuhan lo cuma mengubah suara jadi tulisan di dokumen, jalur yang lebih sederhana sudah ada dan pernah dibahas di [voice typing Google Docs](/artikel/ngetik-tanpa-keyboard-voice-typing-google-docs-gratis/). Transcribe 1 baru terasa bedanya saat rekamannya panjang, pembicaranya banyak, atau istilahnya spesifik.

## Yang Layak Lo Lakukan Minggu Ini

Buka satu video YouTube yang caption otomatisnya biasanya berantakan, lalu nyalakan captionnya dan nilai sendiri hasilnya. Itu cara paling jujur buat merasakan perubahan ini tanpa mengeluarkan uang dan tanpa percaya benchmark siapa pun. Kalau lo punya rekaman kuliah atau rapat yang selama ini malas lo transkrip karena kepanjangan, sekarang alasan kepanjangan itu sudah jauh lebih lemah.

## Sumber

- [Google, Gemini Transcribe 1, 10 Desember 2026](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)
- [Google DeepMind, Gemini Audio AI transcription](https://deepmind.google/models/gemini-audio/ai-transcription/)
- [Google DeepMind, model card Gemini Transcribe 1, 10 Desember 2026](https://deepmind.google/models/model-cards/gemini-transcribe-1/)
- [The Decoder, Google releases Gemini Transcribe 1 and Gemini Transcribe Live 1, 10 Desember 2026](https://the-decoder.com/google-releases-gemini-transcribe-1-and-gemini-transcribe-live-1-with-lower-prices-and-fewer-errors/)
- [Gadgets 360, Google Launches Gemini Transcribe Live 1 and Transcribe 1, 11 Desember 2026](https://www.gadgets360.com/ai/news/google-gemini-transcribe-live-1-audio-models-launched-features-availability-12449309/amp)

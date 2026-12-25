---
title: "LLM-jp-4.2 8B Gratis, Skornya Lewati Model 33B"
seoTitle: "LLM-jp-4.2 8B Gratis, Skornya Lewati Model 33B"
seoDescription: "LLM-jp-4.2 8B gratis dirilis NII Jepang pada 25 Desember 2026 dengan lisensi Apache 2.0. Skor ujinya 67,14 dan melewati model 33B generasi sebelumnya."
description: "LLM-jp-4.2 8B gratis dirilis NII Jepang pada 25 Desember 2026 dengan lisensi Apache 2.0. Skor ujinya 67,14 dan melewati model 33B generasi sebelumnya."
category: berita
tags: ["llm-jp-4.2", "model ai gratis", "apache 2.0", "gguf", "ai lokal"]
author: xdirga
publishedAt: 2026-12-25T17:01:00+07:00
status: published
featured: false
trending: false
cover: /covers/llm-jp-4-2-8b-gratis-lewati-model-33b.jpg
coverAlt: "Kubus kaca magenta kecil yang menyala menekan turun satu sisi timbangan di meja teal gelap, sisi lain berisi kubus cyan lebih besar, laptop kosong di latar, tanpa teks dan tanpa karakter"
---

Bayangin lo punya dua model dari dapur yang sama. Yang satu ukurannya sekitar 8,6 miliar parameter. Yang satu lagi 33 miliar parameter, hampir empat kali lipatnya. Di atas kertas yang besar harusnya menang santai. Hasil uji resmi yang baru keluar justru kebalikannya, dan yang kecil itu sekarang bisa lo unduh gratis.

Model kecilnya bernama llm-jp-4.2-8b-thinking. Dia dirilis pada 25 Desember 2026 oleh pusat riset model bahasa besar di National Institute of Informatics Jepang, sebagai pembuka seri LLM-jp-4.2. Bobotnya diterbitkan terbuka dengan lisensi Apache 2.0, lengkap dengan versi FP8 dan GGUF buat lo yang mau menjalankannya di mesin sendiri.

## Basisnya Sama, Sekolah Lanjutannya yang Beda

Bagian paling menarik dari rilis ini bukan ukurannya. Basis pra pelatihannya sama persis dengan model 8B seri LLM-jp-4.1 yang keluar September 2026. Jadi otaknya tidak diganti. Yang berubah adalah pendidikan lanjutannya sesudah pra pelatihan.

Kali ini timnya memasukkan reinforcement learning ke tahap lanjutan itu. Data latih terbimbingnya disiapkan sekitar 35 miliar token, kira kira tiga kali lipat dari seri sebelumnya. Pasangan jawaban buat tahap preferensinya sekitar 530 ribu pasang, kira kira 1,7 kali lipat dari model 8B sebelumnya. Sebagian data latih yang lisensinya mengizinkan juga ikut diterbitkan, jadi lo bisa mengintip bahan ajarnya, bukan cuma hasil akhirnya.

Fokus latihannya terasa jelas. Penalaran matematika dan sains diperkuat, termasuk soal soal pemrograman yang dibuat dari bank soal Aizu Online Judge. Kemampuan agennya juga dilatih di lingkungan tempat model benar benar menjalankan alat, memeriksa hasil tes, lalu memperbaiki pekerjaannya sendiri kalau masih gagal. Itu pola latihan yang jauh lebih dekat ke cara orang memakai model buat kerja beneran.

## Hitungan Gue dari Tabel Skor Resminya

Angka resminya begini. Skor keseluruhan model baru ini 67,14, naik dari 55,45 pada model 8B sebelumnya. Model 33B generasi sebelumnya berhenti di 65,16. Qwen3.5-9B dari lembaga lain duduk di 67,02, praktis sejajar.

Biar selisihnya tidak cuma jadi angka lewat, gue hitung sendiri dari angka resmi itu.

| Perbandingan versi hitungan gue | Hasilnya |
| --- | --- |
| Kenaikan dari model 8B sebelumnya | 11,69 poin atau sekitar 21,1 persen |
| Keunggulan atas model 33B sebelumnya | 1,98 poin |
| Selisih dengan Qwen3.5-9B | 0,12 poin di atasnya |
| Rasio ukuran model 33B terhadap model baru | Sekitar 3,8 kali lipat |

Kenaikan terbesarnya datang dari tugas agen sebesar 19,89 poin dan penalaran sebesar 15,85 poin. Lima bidang yang diuji adalah pengetahuan, penalaran, coding, mengikuti instruksi, dan agen, dan kelimanya naik. Polanya masuk akal buat lo baca sebagai cerita latihan, bukan cerita ukuran. Modelnya tidak tiba tiba hafal lebih banyak hal. Dia jadi jauh lebih bisa bekerja berurutan dan memikirkan soal sampai selesai.

Kalau lo lagi membandingkan model kecil buat dipakai sendiri, cara membaca seperti ini berguna. Panduan [memilih model AI gratis](/artikel/memilih-model-ai-gratis/) di blog ini membahas urutan pertimbangannya, dan rilis kali ini contoh nyata kenapa angka parameter saja tidak cukup buat memutuskan.

## Yang Bisa Lo Unduh Hari Ini

Total parameternya 8.590.200.832 dengan jendela konteks 65.536 token. Selain bobot utamanya, ada versi FP8 dan GGUF yang lebih ringan buat mesin lokal, plus model pendamping EAGLE-3 buat mempercepat keluaran token lewat cara yang disebut speculative decoding.

Buat lo yang baru mau mulai menjalankan model di laptop, jalur GGUF biasanya yang paling ramah. Artikel [jalankan AI gratis di laptop sendiri pakai Ollama](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) bisa jadi pintu masuknya sebelum lo utak atik model yang satu ini. Bandingkan juga rasanya dengan rilis besar yang gue bahas siang ini, [Hy4.1 Flash open weight 220B tapi aktif 12B](/artikel/hy4-1-flash-open-weight-220b-aktif-12b/), karena dua rilis itu duduk di ujung kebutuhan yang berlawanan.

Model yang lebih besar di seri yang sama belum keluar. Versi 32B-A3B dan 33B dijanjikan menyusul begitu siap. Pertanyaan serunya tentu apakah resep latihan yang sama memberi lompatan sebesar ini juga di ukuran besar, atau model kecil memang punya ruang naik yang lebih lebar.

## Rem yang Wajib Lo Pegang

Semua skor di atas datang dari evaluasi timnya sendiri. Pengaturan buat model baru ini memakai tingkat penalaran tinggi, dan kartu modelnya terang terangan menulis pengaturan inferensi berbeda antar model. Belum ada pengukuran independen yang bisa gue jadikan penyeimbang, jadi angka 67,14 itu gue baca sebagai klaim resmi yang rapi, bukan vonis final.

Kartu modelnya juga menulis peringatan yang tidak boleh lo lewati. Model ini model riset dan pengembangan, bukan buat langsung dipakai di layanan produksi. Keluarannya masih bisa tidak akurat atau tidak pantas, jadi lo tetap wajib mengujinya di kasus lo sendiri sebelum percaya.

Satu hal lagi yang perlu lo sadari sebelum semangat. Seri ini dibangun kuat di bahasa Jepang dan Inggris. Buat kebutuhan bahasa Indonesia, jangan anggap performanya otomatis setara. Uji dulu dengan prompt kerja lo yang sebenarnya, baru putuskan dia layak masuk daftar model lokal lo atau cukup jadi bahan belajar soal resep latihan.

Justru di situ nilai rilis ini buat gue. Dia bukti terbuka bahwa pendidikan lanjutan yang serius bisa mengalahkan keunggulan ukuran hampir empat kali lipat, dan resepnya diterbitkan cukup rinci buat dipelajari siapa saja. Unduh kalau lo penasaran, uji dengan kepala dingin, dan jangan buru buru menaruhnya di depan pelanggan lo.

## Sumber

- [NII, pengumuman resmi LLM-jp-4.2 8B](https://llmc.nii.ac.jp/topics/llm-jp-4-2-8b/)
- [Kartu model resmi llm-jp-4.2-8b-thinking di Hugging Face](https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking)
- [Spectrum Web Co, NII releases LLM-jp-4.2 8B open model](https://www.spectrumweb.co/news/llm-jp-4-2-8b-thinking-open-weights)

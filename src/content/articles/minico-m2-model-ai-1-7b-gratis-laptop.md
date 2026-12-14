---
title: "Minico M2, Model AI 1,7B Gratis yang Mikir Lebih Irit"
seoTitle: "Minico M2, Model AI 1,7B Gratis yang Mikir Lebih Irit"
seoDescription: "Minico M2 dibuka gratis 12 Desember 2026. Model 1,7B ini bisa jalan di laptop, punya tiga level mikir, dan memakai token 22 persen lebih sedikit."
description: "Minico M2 dibuka gratis 12 Desember 2026. Model 1,7B ini bisa jalan di laptop, punya tiga level mikir, dan memakai token 22 persen lebih sedikit."
category: berita
tags: ["Minico M2", "Model AI Gratis", "AI Lokal", "Laptop", "Hugging Face"]
author: xdirga
publishedAt: 2026-12-14T17:02:00+07:00
status: published
featured: false
trending: false
cover: /covers/minico-m2-model-ai-1-7b-gratis-laptop.jpg
coverAlt: "Ilustrasi laptop tertutup di meja teal gelap dengan jalur cahaya magenta dan cyan bercabang dan chip kecil di sampingnya, tanpa teks dan tanpa karakter"
---

Satu koma sepuluh gigabyte. Segitu ukuran berkas terkecil Minico M2 yang bisa lo unduh dan jalankan sendiri, tanpa langganan dan tanpa mengirim pertanyaan lo ke server siapa pun. Buat ukuran model yang bisa mikir sebelum menjawab, angka itu kecil banget.

Minico M2 dibuka untuk diunduh pada 12 Desember 2026 di Hugging Face. Dia model reasoning 1,7 miliar parameter hasil fine tune dari LFM3-1.7B buatan Liquid AI. Yang bikin dia beda dari model kecil lain bukan cuma ukurannya. Lo bisa memilih sendiri seberapa lama dia mikir sebelum menjawab.

## Tiga Gigi Buat Mikir

Ada tiga level usaha yang bisa lo atur. Level low buat jawaban cepat yang hemat token. Level high jadi bawaan dan dipakai di hasil utama mereka. Level max buat soal yang memang butuh mikir panjang.

Di tes mereka sendiri, level low rata rata memakai 2.957 token per jawaban dengan skor rata rata 67,6. Level high memakai 6.787 token dengan skor 75,4. Level max memakai 7.949 token dengan skor 75,8, dan pembuatnya sendiri bilang selisih max lawan high itu tidak jelas bedanya.

| Level | Skor rata rata | Token per jawaban |
| --- | --- | --- |
| low | 67,6 | 2.957 |
| high | 75,4 | 6.787 |
| max | 75,8 | 7.949 |

Pelajaran praktisnya sederhana. Buat tanya jawab ringan, low sudah masuk akal dan jauh lebih irit. Buat soal hitungan atau coding yang agak berat, high adalah titik manisnya. Max cuma layak dicoba kalau lo memang tidak buru buru dan siap menunggu jawaban yang lebih panjang.

## Angka yang Jujur, Bukan Angka Iklan

Bagian paling menarik dari rilis ini justru kejujurannya. Skor rata rata M2 memang 75,4 melawan 73,4 punya model dasarnya di delapan benchmark. Tapi model card resminya langsung menulis bahwa selisih dua poin itu masih di dalam margin kesalahan, dengan interval kepercayaan 95 persen dari minus 0,3 sampai plus 4,3. Kesimpulan mereka sendiri pendek saja. Secara keseluruhan M2 setara dengan model dasarnya, belum terbukti lebih baik.

Yang lebih kokoh adalah keiritannya. M2 memakai rata rata 6.787 token per jawaban, sedangkan model dasarnya 8.683 token. Itu 22 persen lebih sedikit. Hitungan gue sendiri dari angka resmi mereka, selisihnya 1.896 token per jawaban. Kalau lo menjalankan seratus jawaban sejenis, hematnya sekitar 189.600 token. Di laptop sendiri hemat token berarti jawaban selesai lebih cepat dan baterai tidak terkuras buat mikir yang bertele tele.

Tesnya juga bukan tes asal comot. Ada 591 soal dari delapan benchmark, tiap soal dicoba dua kali. Dua benchmark yang hasilnya kalah pun tetap ditampilkan, yaitu MATH-500 dan MMLU-Pro. Model kecil yang berani menampilkan kekalahannya sendiri itu langka, dan itu alasan gue menganggap angka keiritannya layak dipercaya lebih dari sekadar klaim promosi.

## Prompt Satu Baris yang Mengganggu Cerita

Ada satu temuan di model card yang bikin ceritanya makin jujur. Waktu model dasarnya diberi prompt usaha satu baris yang sama seperti punya M2, skornya ikut naik jadi sekitar 75,5, praktis sama dengan M2. Pembuatnya mengakui prompt itu mungkin menjelaskan kenaikan akurasinya. Dari penghematan token sebesar 22 poin, lima belas poin datang dari prompt itu saja, dan training M2 menambah sisanya.

Buat lo sebagai pemakai, itu kabar baik yang tersembunyi. Artinya sebagian manfaat model ini datang dari cara meminta model mengatur usaha mikirnya, dan gagasan itu bisa lo coba juga di model lain yang lo pakai. Kalau lo belum paham kenapa token itu penting, baca dulu [token dan context window itu apa](/artikel/token-context-window-kenapa-chat-ai-tiba-tiba-lupa/) biar hitungan hemat di atas terasa nyata.

Trainingnya sendiri juga tidak pakai klaster raksasa. Satu LoRA peringkat 32 dilatih bertahap lalu digabung ke bobot model, dan semua training yang masuk ke model final berjalan di MacBook Air 32 GB, ditambah satu malam GPU pinjaman buat membuat sebagian jawaban latihan dan menjalankan evaluasi. Model sekecil ini memang lahir dari laptop, jadi wajar kalau dia dirancang buat hidup di laptop juga.

## Jalanin di Laptop Lo

Berkas GGUF buat llama.cpp tersedia dalam empat ukuran. Yang direkomendasikan pembuatnya adalah Q6_K sebesar 1,43 GB. Yang paling kecil Q4_K_M sebesar 1,10 GB. Perintah menjalankannya dari model card resmi begini.

```bash
llama-server -m Minico-M2-1.7B-Q6_K.gguf --jinja -c 32768 --no-reasoning-preserve
```

Angka konteks 32768 di perintah itu jangan lo hapus. Dengan batas itu, alokasi memorinya sekitar 2,0 GB di pengujian mereka. Tanpa batas, server membuka konteks penuh 262.144 token dan alokasinya naik jadi sekitar 5,8 GB. Di MacBook Air M5 32 GB tanpa kipas, kecepatan generate Q6_K terukur sekitar 79 token per detik dan Q4_K_M sekitar 99 token per detik. Angka itu hasil ukur pembuatnya di mesin mereka, jadi laptop lo bisa beda, tapi gambarannya jelas. Ini model yang memang muat dan lincah di mesin rumahan.

Kalau lo belum pernah menjalankan model lokal sama sekali, pijakan awalnya ada di [Ollama, jalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/). Buat memilih ukuran model sesuai RAM lo, lanjut ke [cara memilih model AI gratis](/artikel/memilih-model-ai-gratis/). Ada juga demo browser resmi buat yang mau coba dulu sebelum unduh, dengan unduhan sekitar 1,4 GB dan batas panjang jawaban.

## Batas yang Perlu Lo Pegang

Model 1,7 miliar parameter tetap model kecil. Pembuatnya menulis sendiri bahwa dia bisa salah fakta dan bisa terdengar yakin saat salah. Pemakaian tool dan tugas agen banyak langkah juga tidak masuk tes final mereka, jadi jangan langsung lo pasang jadi otak agen produksi.

Lisensinya LFM Open License v1.0, sama seperti model dasarnya. Buat pemakaian pribadi dan usaha kecil dia gratis diunduh, tapi perusahaan dengan pendapatan tahunan 10 juta dolar AS atau lebih tidak boleh memakainya secara komersial. Baca lisensinya dulu sebelum lo jadikan fondasi produk.

Cara paling waras mencobanya minggu ini sederhana saja. Unduh Q4_K_M kalau RAM lo pas pasan atau Q6_K kalau masih longgar, jalankan dengan perintah di atas, lalu uji tiga level mikirnya memakai soal yang sama dari kerjaan lo sendiri. Catat waktu dan mutu jawabannya. Kalau level low sudah cukup buat separuh kebutuhan lo, model sekecil ini baru saja menghemat banyak waktu tunggu di laptop lo.

## Sumber

- [Minico M2 1.7B, model card resmi di Hugging Face](https://huggingface.co/Mincofficial/Minico-M2-1.7B)
- [Minico M2 1.7B GGUF, berkas llama.cpp resmi](https://huggingface.co/Mincofficial/Minico-M2-1.7B-GGUF)
- [Minico, catatan tanggal buka unduhan 12 Desember 2026](https://dailycited.com/stories/minico/)

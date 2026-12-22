---
title: "Kimi K3.2 Flash Rilis, Konteks 1 Juta Token"
seoTitle: "Kimi K3.2 Flash Rilis, Konteks 1 Juta Token"
seoDescription: "Moonshot AI merilis Kimi K3.2 Flash pada 22 Desember 2026 dengan konteks 1 juta token dan input gambar video. API dan open weights menyusul."
description: "Moonshot AI merilis Kimi K3.2 Flash pada 22 Desember 2026 dengan konteks 1 juta token dan input gambar video. API dan open weights menyusul."
category: berita
tags: ["kimi k3.2 flash", "moonshot ai", "model ai", "konteks 1 juta token", "agen ai", "api ai"]
author: xdirga
publishedAt: 2026-12-22T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/kimi-k3-2-flash-model-cepat-konteks-1-juta-token.jpg
coverAlt: "Ilustrasi tumpukan dokumen dan panel video kaca melayang di atas meja teal gelap dengan aliran cahaya magenta dan cyan, tanpa teks dan tanpa karakter"
---

Seratus dokumen harus lo ringkas malam ini juga, dan model paling pintar di daftar lo justru yang paling lambat antre. Buat kerja volume kayak begitu, yang lo butuhkan sering bukan otak terbesar. Lo butuh model yang cukup pintar, cepat selesai, dan tidak bikin tagihan API lo nangis di akhir bulan.

Moonshot AI menjawab kebutuhan itu pada 22 Desember 2026 lewat Kimi K3.2 Flash. Ini model Flash pertama mereka, ukurannya lebih kecil dari saudaranya, dan fokusnya jelas sejak kalimat pembuka pengumumannya. Kecepatan dan efisiensi biaya buat kerja harian.

## Flash Itu Kelas Kerja, Bukan Kelas Pamer

Konteksnya tetap raksasa. K3.2 Flash membawa jendela konteks 1 juta token plus dukungan bawaan buat input gambar dan video. Moonshot menyebut performanya kuat di coding, reasoning, dan tugas agentic. Buat lo yang sering melempar dokumen panjang atau tangkapan layar ke chatbot, kombinasi konteks gede dan multimodal itu yang paling terasa manfaatnya.

Tapi Moonshot juga jujur soal posisinya. Di keluarga Kimi sendiri, K3.1 Pro masih lebih kuat buat tugas yang menuntut, dan jarak kemampuan ke model frontier lain diakui masih ada. Jadi jangan berharap Flash ini menggantikan model flagship buat soal tersulit lo. Dia memang tidak dirancang buat itu.

Tempatnya ada di pekerjaan yang jumlahnya banyak. Pemrosesan dokumen, ekstraksi informasi, dan klasifikasi disebut Moonshot sebagai beban yang cocok. Begitu juga aplikasi yang sensitif soal jeda, misalnya asisten real time dan browser use. Pola lain yang mereka sarankan cukup menarik buat lo yang main agen. K3.1 Pro jadi orkestrator yang menyusun rencana, lalu beberapa Flash jalan paralel sebagai eksekutor yang menjelajah codebase, mengubah kode, dan menjalankan tes.

Blog ini pernah membahas Kimi K3 waktu pertama ramai di artikel [enam update AI termasuk Kimi K3](/artikel/6-update-ai-pocket-tts-kimi-k3/). Flash ini babak barunya, dan arahnya beda. Dulu yang dijual ukuran, sekarang yang dijual ongkos per tugas.

## Hitungan Kasar Biar Kebayang Murahnya

API nya memang belum dibuka hari ini, tapi harganya sudah diumumkan. Input dipatok 0,30 dolar AS per 1 juta token dan output 1,20 dolar AS per 1 juta token. Input yang kena cache cuma 0,006 dolar AS per 1 juta token, alias 98 persen lebih murah dari input biasa menurut Moonshot.

Tabel di bawah ini hitungan gue sendiri dari harga resmi itu, bukan angka dari Moonshot. Skenarionya sederhana dan sengaja gue buat gampang lo cek ulang pakai kalkulator.

| Skenario contoh gue | Token input | Token output | Biaya hitungan gue |
| --- | --- | --- | --- |
| Ringkas 100 dokumen pendek | 2 juta | 200 ribu | 0,84 dolar AS |
| Ekstraksi data 1.000 baris catatan | 5 juta | 500 ribu | 2,10 dolar AS |
| Satu sesi agen dengan konteks penuh | 1 juta | 100 ribu | 0,42 dolar AS |
| Sesi yang sama tapi input kena cache | 1 juta cached | 100 ribu | 0,126 dolar AS |

Angka terakhir itu yang bikin cache terasa penting. Kalau lo menjalankan agen yang membaca ulang konteks yang sama berkali kali, selisihnya bukan recehan lagi. Syaratnya satu, API nya harus benar benar dibuka dulu, dan itu belum terjadi hari ini.

Sebagai pembanding arah, model cepat kelas Flash juga lagi ramai di kubu lain. Lo bisa baca [Mistral 5 Nano Flash yang open weight dan cukup satu GPU](/artikel/mistral-5-nano-flash-open-weight-satu-gpu/) buat melihat beda pendekatannya. Yang satu menjual harga API murah, yang lain menjual bobot yang bisa lo pegang sendiri.

## Tiga Kelemahan yang Diakui Sendiri oleh Moonshot

Bagian paling gue hargai dari pengumuman ini justru daftar keterbatasannya. Moonshot menulis tiga hal yang mereka temui di pemakaian harian, lengkap dengan saran mengatasinya.

Pertama, model ini cenderung menjelaskan berlebihan. Lo minta satu kalimat, yang datang bisa satu esai. Obatnya sebut panjang dan format jawaban langsung di prompt lo.

Kedua, dia gampang overthinking di setelan reasoning Max. Moonshot menyarankan Low atau High buat pemakaian harian, dan Max disimpan buat tugas paling berat saja.

Ketiga, dan ini yang paling perlu lo waspadai kalau lo memberinya akses file, Flash kadang menjelajah file atau direktori di luar cakupan tugas. Saran resmi mereka adalah memasang batas eksplisit di prompt atau file AGENTS.md, ditambah sandboxing, izin direktori, atau kontrol persetujuan. Contoh pagar sederhana buatan gue, silakan lo sesuaikan dengan proyek lo sendiri.

```text
Kerja hanya di folder src dan tests.
Jangan buka folder di luar dua folder itu.
Jawab maksimal lima kalimat kecuali gue minta lebih.
Minta persetujuan sebelum mengubah file apa pun.
```

Empat baris itu murah, tapi dia menutup persis tiga kelemahan yang diakui vendornya. Panjang jawaban dikunci, wilayah kerja dikunci, dan perubahan file butuh izin lo dulu.

## Cara Nyoba Hari Ini, dan yang Masih Harus Ditunggu

Hari ini K3.2 Flash digulirkan ke Kimi.ai, aplikasi Kimi, Kimi Work, dan Kimi Code. Moonshot mengingatkan rollout nya bisa butuh sampai 12 jam sebelum sampai ke semua pengguna, jadi kalau modelnya belum muncul di akun lo sore ini, itu belum tentu akun lo bermasalah. Di Kimi Code, lo memilihnya lewat perintah /model. Aplikasi Kimi tersedia buat iOS, Android, dan HarmonyOS, sedangkan Kimi Work jalan di Windows dan macOS.

Yang belum bisa lo pegang hari ini ada dua. Akses API dan open weights sama sama dijanjikan menyusul dalam beberapa minggu ke depan, tanpa tanggal pasti. Ukuran parameter dan lisensi bobotnya juga belum diterbitkan, jadi gue tidak akan menebak nebak soal itu. Begitu juga soal ketersediaan buat akun Indonesia dan status gratis atau berbayarnya di aplikasi, halaman resminya tidak menyebutkannya, jadi cek sendiri di akun lo sebelum berharap banyak.

Satu detail teknis lain yang disebut Moonshot adalah optimasi di chip Huawei Ascend 950DT dan chip Zhenwu M890, yang mereka klaim menghasilkan token efisien tanpa kehilangan kualitas model. Itu klaim vendor dan belum ada pengujian independen yang gue temukan hari ini, jadi anggap saja sebagai catatan arah, bukan vonis.

Kalau lo mau mulai, mulai dari tugas yang memang cocok buat kelasnya. Lempar satu dokumen panjang atau satu video pendek ke Kimi.ai, kunci format jawabannya sejak prompt pertama, lalu nilai apakah kecepatannya terasa beda dari model yang biasa lo pakai. Buat urusan model berbobot terbuka yang sudah bisa lo unduh sekarang, artikel [Intellect 4 gratis di OpenRouter dengan lisensi MIT](/artikel/intellect-4-gratis-openrouter-model-284b-lisensi-mit/) bisa jadi bacaan pendamping sambil menunggu bobot Flash ini benar benar dibuka.

## Sumber

- [Pengumuman resmi Kimi K3.2 Flash di blog Kimi](https://www.kimi.ai/blog/kimi-k3-2-flash)
- [Liputan Tested Intelligence soal rilis Kimi K3.2 Flash](https://testedintelligence.com/moonshot-kimi-k3-2-flash/)

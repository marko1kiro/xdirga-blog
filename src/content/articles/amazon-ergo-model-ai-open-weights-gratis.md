---
title: "Amazon Ergo Rilis, Model AI 1,1 Triliun Parameter yang Bobotnya Bisa Lo Unduh Gratis"
seoTitle: "Amazon Ergo, Model AI Open Weights Gratis dari Amazon"
seoDescription: "Amazon Ergo rilis 1 Desember 2026, model AI open weights 1,1 triliun parameter. Bobot gratis diunduh, Bedrock mulai 1 dolar AS per sejuta token."
description: "Amazon Ergo rilis 1 Desember 2026, model AI open weights 1,1 triliun parameter buat coding dan agen AI. Bobotnya gratis diunduh, ini cara makainya."
category: berita
tags: ["Amazon Ergo", "Amazon Bedrock", "AI Gratis", "Open Weights", "Model AI", "AWS re:Invent", "Kiro"]
author: xdirga
publishedAt: 2026-12-02T17:00:00+07:00
status: published
featured: false
trending: false
cover: /covers/amazon-ergo-model-ai-open-weights-gratis.jpg
coverAlt: "Pusat data futuristik dengan rak server bercahaya magenta dan cyan di atas lantai glossy teal gelap, dikelilingi bentuk geometris kaca melayang, tanpa teks dan tanpa karakter"
---

File unduhannya 626 GB. Itu bukan salah ketik. Amazon Ergo, model AI yang Amazon umumkan 1 Desember 2026 di konferensi tahunan AWS di Las Vegas, memang sebesar itu kalau lo unduh bobotnya sendiri. Dan justru di situlah kabar menariknya. Model ini open weights, jadi bobotnya boleh lo unduh, lo jalankan di hardware lo sendiri, lo latih ulang, bahkan lo bangun jadi produk komersial, tanpa bayar lisensi.

Amazon sudah lama jadi raksasa cloud, tapi Ergo adalah model frontier pertama yang mereka bangun sendiri dari nol, dan mereka langsung melepasnya sebagai open weights. Buat lo yang biasa main model AI gratis, ini kabar yang layak lo simak, tapi dengan satu catatan penting. Gratis di sini ada lapisannya, dan tiap lapisan biayanya beda.

## File Unduhannya 626 GB, Kenapa Segede Itu

Ergo dibangun dengan arsitektur mixture of experts. Total parameternya 1,1 triliun, tapi tiap token yang diproses cuma melewati 55 miliar parameter. Ibarat perpustakaan raksasa yang tiap pertanyaan cuma butuh buka beberapa rak, bukan seluruh gedung. Itu yang bikin model sebesar ini masih bisa jalan dengan biaya yang masuk akal.

Context windownya 1 juta token, jadi lo bisa lempar codebase yang panjang atau dokumen yang tebal dalam satu sesi. Output maksimumnya sampai 131.072 token, sekitar 128 ribu token, cukup buat tugas panjang yang hasilnya berlembar lembar. Amazon bilang Ergo dirancang buat tugas agen yang jalan sendiri dalam waktu lama. Modelnya menjelajahi masalah, memverifikasi hasil kerjanya, lalu berhenti setelah tugasnya selesai.

Amazon juga ngasih contoh yang lumayan bikin alis naik. Dari satu prompt tanpa campur tangan manusia, Ergo menulis game catur lengkap dengan lawan komputer, merender cahaya bintang yang membengkok di sekitar lubang hitam, dan memilah email dukungan pelanggan selama satu akhir pekan. Itu contoh dari Amazon sendiri, jadi lo boleh skeptis sampai ada yang nyoba di luar lab mereka.

## Tiga Cara Makai Ergo, Tiga Dompet yang Beda

Kata gratis di berita ini gampang bikin salah paham, jadi mari dipisah dengan rapi. Ada tiga jalan buat makai Ergo, dan biayanya beda beda.

| Cara | Biaya | Yang lo butuh |
| --- | --- | --- |
| Amazon Bedrock | 1 dolar AS per 1 juta token input, 3 dolar AS per 1 juta token output | Akun AWS, bayar per token yang dipakai |
| Kiro | Ikut paket Kiro yang lo pakai | Akun Kiro, Ergo tersedia di Kiro sejak hari peluncuran |
| Unduh bobot sendiri | Lisensi gratis, tanpa biaya lisensi | Ruang kosong 626 GB buat versi MXFP4, hardware yang kuat, dan kesabaran |

Di Bedrock, token input yang ter cache lebih murah lagi, 0,03 dolar AS per 1 juta token. Buat gambaran, prompt sepanjang 10 ribu token di Bedrock biayanya 0,01 dolar AS buat input. Kalau jawabannya sepanjang 10 ribu token, tambah 0,03 dolar AS buat output. Jadi satu percakapan coding yang wajar biayanya receh, bukan puluhan ribu rupiah per chat. Yang mahal justru jalan ketiga, karena bobot 626 GB itu baru versi paling ringkas. Versi MXFP8 butuh 1,17 TB dan versi BF16 butuh 2,22 TB.

## Klaim Kecepatan dan Harganya, Dibaca Apa Adanya

Amazon mengklaim Ergo berjalan di atas 400 token output per detik di Bedrock, dilayani chip Trainium3 mereka. Ada juga mode Turbo di chip Trainium3SR yang tembus 2.200 token output per detik, hampir lima kali lipat. Tapi mode Turbo masih limited preview dan harganya belum diumumkan, jadi jangan dihitung dulu buat rencana anggaran.

Di sisi benchmark, Amazon mengklaim Ergo peringkat pertama di antara model open weights Amerika Serikat pada ketujuh benchmark coding yang mereka laporkan. Pada tugas held out, tugas nyata dari berbagai bisnis Amazon yang datanya sengaja tidak dipakai buat latih, Amazon mengklaim Ergo mengungguli semua model open weights yang mereka uji, plus model proprietary generasi sebelumnya seperti GPT 5.5 dan Opus 4.8. Pada benchmark AI SWE, rata ratanya 14,3 menit dan 1,41 dolar AS per tugas, 50 persen lebih cepat dari Kimi K3.1 Pro dengan biaya sekitar 10 persen lebih rendah.

Semua angka di atas adalah klaim Amazon sendiri. Saat artikel ini ditulis, belum ada pengujian independen yang selesai dan bisa dibandingkan. Jadi bacalah sebagai janji pabrik, bukan hasil uji lapangan. Kalau lo pernah kecewa sama benchmark yang terlalu manis, sikap lo sudah benar.

## Yang Belum Bisa dan yang Masih Tanda Tanya

Ergo cuma bisa baca teks. Model ini tidak bisa melihat gambar, screenshot, atau diagram, jadi jangan harap dia bisa bantu baca tampilan error dari tangkapan layar. Buat tugas yang butuh mata, lo tetap butuh model lain.

Lisensinya juga punya satu syarat yang layak lo tahu. Lisensi open weights Ergo memang gratis dan membolehkan pemakaian komersial, tapi penyedia layanan model besar dengan pendapatan gabungan di atas 20 juta dolar AS dalam 12 bulan berturut turut wajib memperoleh perjanjian tertulis terpisah dengan Amazon sebelum menawarkan Ergo sebagai layanan. Buat pengguna biasa dan perusahaan kecil, syarat ini tidak kena. Buat yang berencana jualan akses Ergo sebagai layanan, ini gerbang yang harus dilewati dulu.

Terakhir, privasi di Bedrock ditulis dengan jelas oleh Amazon. Ergo berjalan dengan zero data retention, Amazon tidak menyimpan prompt atau output lo, dan data lo tidak dipakai buat melatih model. Kalau lo unduh dan jalankan sendiri, tanggung jawab evaluasinya pindah ke tangan lo sendiri, itu kata Amazon di pengumumannya.

## Kalau Lo Penasaran, Mulai dari yang Paling Murah

Jalan paling gampang buat nyoba Ergo adalah lewat Kiro, karena Amazon bilang modelnya tersedia di Kiro sejak hari peluncuran. Kalau lo sudah pakai Kiro buat coding, Ergo tinggal dipilih di sana. Jalan kedua adalah Bedrock, cocok buat lo yang mau hitung biaya per token dan butuh kontrol penuh lewat API. Jalan ketiga, unduh bobot 626 GB, cuma masuk akal kalau lo punya hardware yang kuat dan alasan yang jelas, misalnya riset atau fine tune dengan data sendiri. Buat sekadar coba coba, dua jalan pertama sudah cukup.

Sebelum lo pindah haluan dari model yang biasa lo pakai, ada satu tes sederhana yang bisa lo lakuin. Ambil satu tugas coding kecil yang sudah pernah lo kerjakan dengan model lain, kerjakan ulang dengan Ergo, lalu bandingkan waktunya dan berapa token yang kepakai. Angka benchmark Amazon boleh lo dengar, tapi keputusan lo sebaiknya datang dari tugas lo sendiri. Kalau hasilnya memang lebih cepat dan lebih murah, Ergo pantas masuk daftar model harian lo. Kalau tidak, ya sudah, model gratisan lain masih banyak yang bisa lo jajal, misalnya lewat panduan [memilih model AI gratis](/artikel/memilih-model-ai-gratis/) atau coba jalanin AI di laptop sendiri pakai [Ollama](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/).

## Sumber

- [Amazon, Introducing Amazon Ergo, 1 Desember 2026](https://www.aboutamazon.com/amazon-ergo)
- [Hugging Face, Amazon-FMR/Ergo model card](https://huggingface.co/Amazon-FMR/Ergo)
- [SiliconANGLE, AWS adds open-weight AI model Ergo for agentic coding and complex workloads, 1 Desember 2026](https://siliconangle.com/2026/12/01/aws-adds-open-weight-ai-model-ergo-for-agentic-coding-and-complex-workloads/)
- [The Register, Amazon is back in the LLM race with open-weights Ergo, 2 Desember 2026](https://www.theregister.com/ai-and-ml/2026/12/02/amazon-is-back-in-the-llm-race-with-open-weights-ergo/5313855)

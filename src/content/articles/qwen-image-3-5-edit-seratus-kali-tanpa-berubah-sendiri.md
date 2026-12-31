---
title: "Qwen-Image-3.5 Rilis, Edit Gambar Seratus Kali Tanpa Berubah Sendiri"
seoTitle: "Qwen-Image-3.5 Rilis, Edit Gambar Seratus Kali Tanpa Berubah Sendiri"
seoDescription: "Qwen-Image-3.5 dirilis Alibaba 30 Desember 2026 lewat API. Model gambar ini mengklaim konsisten lebih dari seratus edit, menerima 10 gambar referensi, dan mengeluarkan PNG transparan asli."
description: "Qwen-Image-3.5 dirilis Alibaba 30 Desember 2026 lewat API. Model gambar ini mengklaim konsisten lebih dari seratus edit, menerima 10 gambar referensi, dan mengeluarkan PNG transparan asli."
category: berita
tags: ["qwen-image-3.5", "alibaba", "model gambar ai", "edit gambar ai", "api gambar"]
author: xdirga
publishedAt: 2026-12-31T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/qwen-image-3-5-edit-seratus-kali-tanpa-berubah-sendiri.jpg
coverAlt: "Satu bingkai gambar bercahaya magenta dan cyan dikelilingi rantai bingkai kecil yang berputar dan panel transparan kotak kotak di latar teal gelap, tanpa teks dan tanpa karakter"
---

Pernah lo edit gambar pakai AI lalu wajahnya pelan pelan jadi orang lain. Awalnya cuma ganti warna baju. Edit berikutnya rambutnya berubah. Tiga edit lagi tulisannya mulai meleleh. Masalah menyebalkan itu yang coba diserang Qwen-Image-3.5, model gambar baru Alibaba yang dirilis 30 Desember 2026.

Janji utamanya bukan gambar yang lebih wah dari nol. Janjinya adalah gambar yang tetap diam di bagian yang tidak lo suruh berubah. Alibaba mengklaim model ini bisa membatasi perubahan ke area yang diminta dan menjaga konsistensi setingkat piksel di area lain selama lebih dari seratus putaran edit. Klaim itu masih klaim pembuat dengan contoh pilihan mereka sendiri, jadi anggap sebagai bahan uji, bukan garansi. Tetapi arahnya jelas dan memang itu titik sakit editor gambar AI selama ini.

## Satu Model Buat Bikin Sekaligus Merevisi

Qwen-Image-3.5 menggabungkan pembuatan gambar dari teks, pembuatan gambar dari gambar, dan edit beruntun dalam satu model. Di blog resminya, tim Qwen bilang model ini lebih cepat dari pendahulunya, lebih nurut instruksi, dan lebih baik menjaga bagian gambar yang ingin lo pertahankan. Bagian lebih cepat itu tidak disertai tabel waktu atau metode ukur, jadi jangan lo kutip sebagai angka. Yang bisa lo pegang adalah daftar kemampuannya dan cara aksesnya.

Aksesnya lewat API di Model Studio dan QwenCloud dengan ID model qwen-image-3.5. Ini penting karena keluarga Qwen sebelumnya membuat banyak orang terbiasa mengunduh bobot dan menjalankan sendiri. Kali ini materi rilisnya tidak memuat jumlah parameter dan tidak ada repo bobot yang menyertainya. Jadi ini layanan berbayar per gambar, bukan model gratis yang bisa lo pasang di laptop. Kalau lo mencari yang bisa jalan lokal, artikel [Qwen4 35B open weight gratis dari Alibaba](/artikel/qwen4-35b-a3b-model-open-weight-gratis-alibaba/) membahas jalur yang berbeda itu.

Contoh demo yang dipamerkan Alibaba memang sengaja ekstrem. Ada urutan ganti pakaian Mona Lisa sampai 500 kali, surat tulisan tangan yang dibangun satu karakter demi satu karakter, dan kalender yang berganti hari sepanjang 2026 dengan komposisi tetap. Lo tidak perlu percaya semuanya mentah mentah. Nilai contoh itu ada pada pola ujinya. Mereka menguji ingatan visual model, bukan cuma keindahan satu gambar.

## Sepuluh Referensi Sekali Jalan, Transparan Sejak Lahir

Kemampuan kedua yang langsung kepakai adalah sepuluh gambar referensi dalam satu permintaan. Lo bisa menyerahkan orang, produk, properti, dan latar sebagai referensi terpisah, lalu model menyatukannya sambil menyelaraskan skala, perspektif, dan cahaya. Buat foto produk dan iklan, itu menghemat banyak putaran coba coba. Batas teknisnya juga sudah terdokumentasi. Gambar referensi maksimal 10 MB, sisi gambar antara 1 sampai 8000 piksel, dan rentang yang direkomendasikan 384 sampai 2048 piksel.

Kemampuan ketiga adalah keluaran transparan asli berformat RGBA. Kanal alfanya mencatat tingkat transparansi tiap piksel, jadi hasil PNG bisa langsung lo tempel ke poster, slide, halaman web, atau mesin game tanpa langkah potong latar tambahan. Rambut halus dan kaca tembus cahaya adalah kasus yang biasanya rusak oleh alat hapus latar biasa, dan di situlah transparansi bawaan terasa bedanya.

Soal teks, model ini diklaim bisa merender tulisan dalam puluhan bahasa termasuk Inggris, Jepang, Korea, Spanyol, Arab, dan Hindi, bahkan mencampur beberapa aksara dalam satu gambar. Buat materi promosi banyak bahasa itu menarik, tetapi tulisan hasil AI tetap wajib lo baca ulang huruf demi huruf sebelum naik cetak. Model yang rapi di contoh resmi belum tentu rapi di nama merek lo.

Kalau lo selama ini memakai alat gambar gratisan, bandingkan dulu kebutuhan lo lewat artikel [AI gambar gratis Leonardo Canva dan Gemini](/artikel/ai-gambar-gratis-leonardo-canva-gemini/). Qwen-Image-3.5 masuk akal saat revisi beruntun dan konsistensi adalah masalah utama lo, bukan saat lo cuma butuh satu ilustrasi cepat.

## Dua Saklar API yang Menentukan Cara Pakai

Di balik layar ada dua parameter baru yang hanya berlaku untuk model ini, namanya consistent_edit dan force_rgba. Yang pertama menyalakan mode edit beruntun yang menjaga area di luar permintaan lo. Yang kedua memaksa keluaran transparan. Keduanya tidak bisa dinyalakan bersamaan dalam satu permintaan, jadi lo harus memilih jaminan mana yang lebih penting di tiap langkah.

Detail kecil yang gampang bikin bug adalah soal gambar dasar. Kalau lo mengirim banyak referensi dalam mode edit konsisten, model memilih gambar pertama sesudah penulisan ulang prompt sebagai dasar. Artinya gambar yang diedit bisa bukan gambar yang lo maksud. Cara aman yang disarankan dokumentasinya adalah mengirim satu gambar referensi saja per putaran, lalu hasil putaran itu menjadi referensi putaran berikutnya.

Pola loop sederhananya kira kira seperti ini. Ini ilustrasi alur dari perilaku parameter yang terdokumentasi, bukan salinan resmi, jadi sesuaikan nama field dengan referensi API saat lo implementasi.

```python
gambar = gambar_awal
for instruksi in daftar_revisi:
    hasil = panggil_api(
        model="qwen-image-3.5",
        prompt=instruksi,
        image=[gambar],
        consistent_edit=True,
    )
    gambar = hasil
```

Perhatikan gambar yang dikirim selalu satu. Dengan begitu lo tahu persis mana dasar tiap revisi, dan kalau putaran ke dua puluh mulai melenceng, lo bisa mundur ke hasil putaran ke sembilan belas tanpa mengulang dari awal. Simpan tiap hasil antara, jangan timpa. Kebiasaan sederhana itu yang membedakan editor beneran dari tombol acak.

## Hitungan Seratus Edit Ternyata Dua Dolar

Harga yang tercantum untuk cakupan Singapore International adalah 0,012 dolar AS per gambar keluaran 1K, 0,024 dolar AS per keluaran 2K, dan 0,008 dolar AS per gambar masukan. Harga bisa beda menurut wilayah penempatan, jadi cek baris wilayah yang benar benar lo pakai sebelum menyusun anggaran.

Dari angka itu gue hitung skenario seratus putaran edit. Ini elemen hitungan sendiri dari harga resmi di atas, bukan tarif paket dari Alibaba.

| Skenario | Hitungan | Total |
| --- | --- | --- |
| Seratus keluaran 1K saja | 100 kali 0,012 dolar AS | 1,20 dolar AS |
| Seratus putaran lengkap 1K | 100 kali 0,012 ditambah 100 kali 0,008 dolar AS | 2,00 dolar AS |
| Seratus keluaran 2K saja | 100 kali 0,024 dolar AS | 2,40 dolar AS |
| Sepuluh referensi satu permintaan 1K | 10 kali 0,008 ditambah 0,012 dolar AS | 0,092 dolar AS |

Angkanya kecil, tetapi meterannya jalan per gambar berhasil, bukan per sesi kerja. Editor interaktif yang otomatis menjalankan revisi di latar belakang bisa diam diam menghabiskan anggaran kalau tidak lo pasang batas per sesi dan penghitung yang terlihat pengguna. Di situlah biaya model gambar biasanya bocor, bukan di harga satuannya.

## Yang Belum Terbukti dan Cara Mengujinya Sendiri

Alibaba tidak menerbitkan jumlah parameter, tabel skor pembanding dengan kondisi uji, sebaran waktu pembuatan, atau tingkat kegagalan rantai edit panjang. Contoh 500 edit adalah urutan pilihan pembuat, bukan hasil uji acak dari prompt pengguna biasa. Jadi posisi paling jujur hari ini adalah model ini menjanjikan mekanisme yang tepat, dan buktinya masih harus lo kumpulkan di aset lo sendiri.

Uji kecil yang masuk akal sebelum lo komitmen. Ambil satu foto produk asli lo, jalankan rantai 25 revisi kecil, lalu bandingkan area yang tidak pernah lo sentuh antara hasil pertama dan terakhir. Sesudah itu coba satu komposit sepuluh referensi dan satu potongan transparan bertepi rumit seperti rambut atau kaca. Tiga uji itu menjawab hampir semua klaim besar rilis ini dalam sekali duduk.

Buat konteks gambar AI lain yang baru rilis, lo bisa baca juga [Nano Banana 3 model gambar Google Gemini](/artikel/nano-banana-3-model-gambar-google-gemini/) supaya perbandingannya tidak cuma dari brosur satu pihak.

Pada akhirnya Qwen-Image-3.5 menarik bukan karena dia bisa menggambar, semua model sekarang bisa menggambar. Dia menarik karena dia berjanji tidak mengubah yang tidak lo suruh. Kalau janji itu tahan di aset lo sendiri, revisi gambar AI berubah dari judi menjadi pekerjaan. Kalau tidak tahan, lo baru saja menghemat uang dengan mengetahuinya dari 25 edit, bukan dari 500.

Sumber bacaan lo bisa mulai dari [blog resmi Qwen](https://qwen.ai/blog?id=qwen-image-3.5) dan [liputan FlowSynt yang memeriksa dokumen API dan harga resminya](https://news.flowsynt.com/qwen-image-3-5-api-only-generation-editing-2026-12-30/).

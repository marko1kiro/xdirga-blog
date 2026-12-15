---
title: "Sakana Code Rilis Open Source, Kredit 10 Dolar Buat Coba Fugu Max v2"
seoTitle: "Sakana Code Rilis Open Source, Kredit 10 Dolar Buat Coba Fugu Max v2"
seoDescription: "Sakana AI merilis agen coding Sakana Code sebagai open source Apache 2.0 plus model orkestrasi Fugu Max v2. Ada kredit 10 dolar sampai 31 Januari 2027."
description: "Sakana AI merilis agen coding Sakana Code sebagai open source Apache 2.0 plus model orkestrasi Fugu Max v2. Ada kredit 10 dolar sampai 31 Januari 2027."
category: berita
tags: ["Sakana Code", "Fugu Max v2", "Sakana AI", "Agen Coding", "Open Source"]
author: xdirga
publishedAt: 2026-12-15T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/sakana-code-open-source-fugu-max-v2.jpg
coverAlt: "Ilustrasi laptop berlayar bilah cahaya magenta dan cyan di meja teal gelap, dikelilingi panel transparan dan simpul rute bercahaya, tanpa teks dan tanpa karakter"
---

Yang dibuka Sakana AI hari ini bukan modelnya. Yang dibuka adalah kerangka di sekeliling model, lapisan yang selama ini menentukan agen coding lo terasa pintar atau malah ngeselin. Namanya Sakana Code, dirilis 15 Desember 2026 bareng Fugu Max v2, dan mesin inti plus CLI-nya bisa lo ambil dari GitHub dengan lisensi Apache 2.0.

Buat lo yang baru dengar nama Sakana, mereka lab AI asal Jepang yang aplikasi mobilenya pernah dibahas di [Sakana AI rilis aplikasi mobile gratis](/artikel/sakana-ai-app-aplikasi-mobile-gratis/). Rilisan kali ini beda kelas. Ini alat yang kata Sakana mereka pakai sendiri buat coding, nulis dokumen, dan riset di seluruh perusahaan, persis alat yang sama yang sekarang dilepas ke publik.

## Kerangka yang Biasanya Terkunci, Sekarang Terbuka

Agen coding itu dua lapis. Lapis pertama modelnya, lapis kedua harness atau kerangkanya, yaitu bagian yang ngatur konteks apa yang dikirim ke model, alat apa yang boleh dipanggil, dan gimana langkah demi langkah tugas dijalankan. Selama ini lapis kedua itu kotak hitam di hampir semua produk. Sakana membukanya dan bilang loop kontrol, perangkat alat, middleware, sampai antarmuka penggunanya bisa lo ganti sebagai plugin.

Bahkan prompt sistem yang dikirim ke model dibuat sebagai template yang bisa lo baca dan tulis ulang dari layar pengaturan. Kalau lo mau lebih jauh, middleware sendiri bisa lo tulis pakai WebAssembly dan jalan langsung di dalam harness-nya. Buat developer yang suka ngoprek, ini undangan yang jarang ada dari lab sekelas ini.

Cara pakainya sendiri tetap sederhana. Lo jelaskan tugasnya pakai bahasa biasa, agennya menganalisis kode dan file referensi lalu menunjukkan pratinjau perubahan yang diusulkan. Perintah baru dijalankan setelah lo kasih izin, dan tiap aksi dijelaskan pakai bahasa yang gampang diikuti. Di luar kode, dokumen, dataset, atau spreadsheet bisa lo lempar ke dia dan diubah jadi laporan lengkap dengan sumber yang dikutip dan grafik yang rapi.

## Fugu Max v2, Model yang Isinya Banyak Model

Pasangan Sakana Code adalah Fugu Max v2, dan ini bagian yang bikin rilisan ini menarik. Fugu bukan satu model tunggal. Dia model orkestrasi yang menggabungkan banyak model terbuka, tertutup, dan yang sudah disesuaikan, lalu dilatih ujung ke ujung buat membagi tiap potongan pekerjaan ke model yang paling cocok. Ibaratnya bukan satu pekerja serbabisa, melainkan mandor yang tahu siapa yang harus ngerjain apa.

Versi kedua ini dilatih bertahap, mulai dari mengejar performa murni lalu pelan pelan diberi imbalan buat strategi orkestrasi yang lebih hemat biaya. Ada juga kemampuan pindah rute di tengah jawaban kalau ada penyedia yang tumbang, jadi lo tidak tergantung ke satu penyedia saja. Harganya dipasang 1 dolar per 1 juta token masukan, 4,5 dolar per 1 juta token keluaran, dan 0,1 dolar per 1 juta token yang kena cache. Buat ukuran model yang mengklaim sekelas frontier, angka itu tergolong murah.

Klaim performanya juga berani. Di Terminal-Bench 4.0 dia mencatat skor 72,2 dengan biaya 1,53 dolar per tugas, di DeepSWE skornya 85,0 dengan biaya 0,56 dolar per tugas. Tapi pegang remnya di sini. Skor Fugu Max v2 berasal dari pengujian Sakana sendiri yang dirata rata dari tiga kali pengulangan, sedangkan skor model pembanding diambil dari evaluasi pihak ketiga yang pengaturannya beda beda. Sakana menulis catatan itu terang terangan di halaman resminya, dan kejujuran semacam itu layak dihargai, tapi artinya angka tadi belum bisa lo telan sebagai vonis final.

Ada satu detail lain yang menunjukkan mereka serius soal kejujuran benchmark. Satu benchmark bernama SWE-PolyBench Verified dikeluarkan dari rata rata harness mereka karena sebagian agen dalam pengujian itu mengunduh jawaban referensi tugasnya gara gara jaringan tidak diisolasi. Banyak lab akan diam saja soal itu. Sakana malah menuliskannya.

## Kredit 10 Dolar Itu Cukup Buat Apa

Sakana Code bisa lo pakai lewat aplikasi desktop macOS atau CLI buat macOS dan Linux, dengan Fugu Max v2 terpasang sebagai model bawaan. Windows belum didukung, dan Sakana bilang akan mengabari begitu siap. Buat nyoba, ada kredit 10 dolar yang berlaku sampai 31 Januari 2027 selama persediaan masih ada, setelah lo daftar akun di platform API mereka.

Biar kebayang nilainya, blog ini hitung sendiri dari angka resmi Sakana. Dalam pengujian harness mereka, Sakana Code dengan Fugu Max v2 menghabiskan rata rata 0,33 dolar per tugas di mode high dan 0,57 dolar per tugas di mode xhigh. Kredit 10 dolar dibagi angka itu berarti kira kira 30 tugas di mode high atau sekitar 17 tugas di mode xhigh. Itu hitungan kasar dari benchmark mereka, bukan janji, karena tugas lo bisa jauh lebih ringan atau lebih berat. Tapi cukup buat merasakan sendiri apakah agen ini cocok sama cara kerja lo, tanpa keluar duit dulu.

Kalau lo pakai Linux atau macOS dan mau langsung coba CLI-nya, perintah resmi dari Sakana begini.

```bash
curl -fsSL https://dl.code.sakana.ai/cli/install.sh | sh
```

Seperti biasa, baca dulu isi skripnya sebelum lo jalankan, apalagi ini alat yang nantinya bakal menjalankan perintah di mesin lo dengan izin lo. Kebiasaan itu berlaku buat semua installer model begini, bukan cuma Sakana.

## Kenapa Rilisan Ini Layak Diperhatikan

Perang agen coding selama ini kebanyakan soal siapa modelnya paling pintar. Sakana menggeser pertanyaannya jadi siapa kerangkanya paling bisa dipercaya dan paling murah dioperasikan. Data mereka sendiri menunjukkan harness berpengaruh nyata, karena model yang sama bisa dapat skor beda di kerangka yang beda. Kalau klaim itu bertahan di pengujian independen, artinya lo tidak harus selalu mengejar model termahal buat dapat hasil bagus.

Buat pembaca di Indonesia, tidak ada batas wilayah yang diumumkan di halaman rilisnya, beda dengan beberapa rilisan minggu ini yang masih mengunci Indonesia di luar. Syarat nyatanya cuma dua, perangkat macOS atau Linux dan akun Sakana. Kredit 10 dolarnya juga punya tanggal kedaluwarsa yang jelas, jadi kalau lo penasaran, minggu ini waktu yang masuk akal buat daftar dan nyoba satu tugas beneran dari proyek lo sendiri, lalu nilai hasilnya pakai mata lo sendiri, bukan pakai tabel benchmark siapa pun.

## Sumber

- [Sakana Code and Fugu Max v2, halaman resmi Sakana AI](https://sakana.ai/sakana-code-release/)
- [Sakana AI releases open source coding agent and Fugu Max v2, Unite.AI](https://www.unite.ai/sakana-ai-releases-open-source-coding-agent-and-fugu-max-v2/)

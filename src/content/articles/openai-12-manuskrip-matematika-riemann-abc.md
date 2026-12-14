---
title: "OpenAI Rilis 12 Manuskrip Matematika, Klaim Riemann Belum Terbukti"
seoTitle: "OpenAI Rilis 12 Manuskrip Matematika, Klaim Riemann Belum Terbukti"
seoDescription: "OpenAI menambah 12 manuskrip matematika pada 12 Desember 2026 dengan klaim Riemann, abc, dan Schanuel. Statusnya masih klaim yang belum terverifikasi."
description: "OpenAI menambah 12 manuskrip matematika pada 12 Desember 2026 dengan klaim Riemann, abc, dan Schanuel. Statusnya masih klaim yang belum terverifikasi."
category: berita
tags: ["OpenAI", "Matematika", "Riemann", "Lean", "AI"]
author: xdirga
publishedAt: 2026-12-14T13:41:00+07:00
status: published
featured: false
trending: false
cover: /covers/openai-12-manuskrip-matematika-riemann-abc.jpg
coverAlt: "Ilustrasi abstrak garis vertikal bercahaya magenta di bidang teal gelap dengan titik titik cyan dan kurva halus, tanpa teks dan tanpa karakter"
---

Judul yang beredar gampang bikin lo lompat ke kesimpulan paling heboh. AI memecahkan Riemann. Kedengarannya selesai, padahal kata yang jujur buat kabar ini jauh lebih pendek dan jauh lebih hati hati. Klaim.

OpenAI menambah dua belas manuskrip baru ke repositori publik openai/math pada Sabtu 12 Desember 2026, tercatat masuk pukul 17.28 UTC. Isinya menyentuh tiga nama besar teori bilangan sekaligus, yaitu hipotesis Riemann dalam bentuk yang diperluas, konjektur abc, dan konjektur Schanuel. Sampai artikel ini ditulis, klaim klaim itu belum terverifikasi dan belum melewati penelaahan sejawat. Jadi yang rilis minggu ini adalah dokumennya, bukan vonis matematikanya.

## Dua Belas Dokumen, Tiga Keluarga

Pembagiannya rapi. Delapan manuskrip masuk keluarga transendensi dan di dalamnya ada klaim bukti Schanuel. Tiga manuskrip masuk keluarga masalah Diophantine dan di dalamnya ada klaim soal abc. Satu manuskrip berdiri sendiri buat hipotesis Riemann yang diperluas bagi fungsi zeta Dedekind.

Sesudah tambahan ini katalog repositorinya memuat 748 manuskrip dalam 379 keluarga hasil. Angka itu penting buat konteks. Ini bukan satu paper tunggal yang diumumkan dengan fanfare, melainkan tumpukan besar hasil mentah yang terus ditambah, dan OpenAI sendiri membingkainya begitu.

Klaim Riemannnya berbunyi bahwa untuk setiap medan bilangan, nol nontrivial fungsi zeta Dedekindnya terletak di garis kritis. Kasus bilangan rasional dari pernyataan itu memberikan hipotesis Riemann yang klasik. Dengan kata lain klaimnya memang mencakup soal terkenalnya, bukan cuma kerabat jauhnya. Justru karena sebesar itu, standar buktinya juga harus sebesar itu.

## Tangga Verifikasi yang Jangan Lo Lompat

Bagian paling berguna dari kabar ini bukan hebohnya, tapi cara membacanya. Gue susun tangganya dari yang paling lemah sampai yang paling kuat, dan posisi kabar ini gue tandai apa adanya.

| Anak tangga | Artinya | Status kabar ini |
| --- | --- | --- |
| Manuskrip terbit | Dokumen bisa dibaca publik | Sudah, sejak 12 Desember 2026 |
| Formalisasi Lean | Langkah bukti ditulis dalam bahasa yang bisa dicek komputer | Ada buat hasil utama menurut laporan rilisnya |
| Cek Lean independen | Pihak luar menjalankan pemeriksanya sendiri | Dilaporkan lulus buat cek yang selesai dijalankan |
| Pernyataan cocok dengan paper | Rumusan formalnya benar benar mengatakan hal yang diklaim papernya | Masih pertanyaan terpisah menurut pemeriksanya |
| Penelaahan sejawat | Matematikawan luar menguji isi dan maknanya | Belum |

Perhatikan celah di tengah tangga itu. Pemeriksa independen melaporkan cek Lean yang mereka selesaikan semuanya lulus. Tapi salah satu pemeriksa juga mengingatkan bahwa pernyataan yang dicek adalah pernyataan di berkas tantangan OpenAI, dan apakah pernyataan itu mengatakan hal yang diklaim papernya adalah pertanyaan terpisah yang tidak diselesaikan oleh cek tersebut.

Itu bukan detail teknis remeh. Komputer bisa memastikan sebuah rumusan formal terbukti dengan sah, sementara manusia tetap harus memastikan rumusannya tidak diam diam lebih lemah, lebih sempit, atau bergeser dari klaim besar di judulnya. Di situlah kerja matematikawan tetap tidak tergantikan oleh tombol hijau.

## OpenAI Sendiri Ngasih Rem

Remnya justru datang dari repositori OpenAI sendiri. Manuskrip manuskrip itu disebut dihasilkan oleh model internal OpenAI yang tidak dinamai. OpenAI juga menulis bahwa manuskrip ini paling tepat dipahami sebagai data riset mentah, bukan paper akademik yang sudah dipoles. Ada peringatan lain bahwa sebagian hasil yang tidak diformalkan bisa saja bermasalah.

Di seluruh repositori, sekitar 42 persen hasil utamanya punya formalisasi Lean. Angka itu angka katalog keseluruhan, bukan jaminan bahwa setiap klaim baru minggu ini sudah terkunci rapi. Membaca angka katalog sebagai stempel buat satu klaim spesifik adalah kesalahan yang gampang banget kejadian kalau lo cuma membaca judul.

Kebiasaan memeriksa klaim per klaim seperti ini pernah gue bahas panjang lebar di [cara cek jawaban AI biar lo nggak ketipu halusinasi](/artikel/cara-cek-jawaban-ai-halusinasi-klaim-per-klaim/). Prinsipnya sama persis di sini, cuma skalanya naik dari jawaban chatbot ke soal yang umurnya lebih dari seabad. Dan kalau lo mau konteks kenapa lab AI lagi gencar mendorong batas modelnya, ada juga bahasan [batas pretraining AI](/artikel/openai-perplexity-and-intelligence-batas-pretraining-ai/) di blog ini.

## Kenapa Kabar Ini Tetap Penting Walau Belum Terbukti

Jangan salah baca kehati hatian ini sebagai penolakan. Ada hal yang benar benar baru di sini. Sebuah model internal yang tidak dirilis menghasilkan tumpukan manuskrip yang berani menyentuh soal soal paling terkenal, lalu hasilnya ditaruh di tempat publik lengkap dengan formalisasi yang bisa dijalankan ulang orang luar dalam hitungan jam. Itu cara publikasi yang jauh lebih bisa diuji daripada sekadar pengumuman di panggung.

Nilai beritanya ada di keterujiannya. Matematikawan mana pun sekarang bisa membuka dokumennya, menjalankan ceknya, lalu menyerang bagian yang paling rapuh, yaitu apakah rumusan formalnya setia pada klaimnya. Kalau serangan itu gagal dan penelaahan sejawat menguatkan, barulah kata klaim boleh naik kelas. Kalau ditemukan celah, koreksinya juga akan tercatat di tempat yang sama.

Buat lo yang membaca dari luar bidang ini, pegangan praktisnya sederhana. Setiap kali ada judul yang bilang AI memecahkan soal legendaris, tanyakan tiga hal sebelum ikut menyebarkan. Siapa yang sudah memeriksa dari luar labnya. Apakah yang dicek komputer sama persis dengan yang diklaim judulnya. Dan apakah labnya sendiri menyebut hasilnya final atau mentah.

Di kabar ini jawaban ketiganya masih menahan kita di kata klaim. Dua belas manuskripnya nyata, tanggal rilisnya nyata, cek Lean awalnya dilaporkan lulus, dan sisanya masih pekerjaan rumah komunitas matematika. Itu sudah cukup besar tanpa perlu dibumbui jadi kepastian.

## Sumber

- [Repositori openai/math di GitHub](https://github.com/openai/math)
- [Daily Update 13 December 2026, On The Wire](https://onthewire.ai/article/daily-update-13-december-2026-openai-posts-a-lean-proof-it-says-establishes-the-)
- [Unproven OpenAI math manuscripts claim abc and Riemann proofs, Big Tech and AI](https://bigtechandai.com/news/openai-math-manuscripts-abc-riemann/)
- [OpenAI Posts AI Written Math Papers Claiming Riemann and abc Proofs, AI Parabellum](https://aiparabellum.com/openai-math-preprints-riemann-abc-schanuel-claims/)

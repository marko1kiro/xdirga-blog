---
title: "Chrome Tolak Sertifikat P-256 Mulai 15 Maret 2027"
seoTitle: "Chrome Tolak Sertifikat P-256 Mulai 15 Maret 2027"
seoDescription: "Chrome berhenti mempercayai sertifikat CA P-256 mulai 15 Maret 2027 setelah OpenAI dan Anthropic menemukan celah di enkripsi internet, ini yang sudah pasti."
description: "Chrome berhenti mempercayai sertifikat CA P-256 mulai 15 Maret 2027 setelah OpenAI dan Anthropic menemukan celah di enkripsi internet. Ini yang sudah pasti dan yang masih dirahasiakan."
category: berita
tags: ["Chrome", "P-256", "Enkripsi", "Pascakuantum", "OpenAI", "Anthropic", "Mozilla", "TLS"]
author: xdirga
publishedAt: 2026-12-06T12:40:00+07:00
status: published
featured: false
trending: false
cover: /covers/chrome-tolak-sertifikat-p-256-15-maret-2027.jpg
coverAlt: "Ilustrasi abstrak gembok digital dan rantai sertifikat bercahaya magenta dan cyan di atas latar teal gelap, tanpa teks dan tanpa karakter"
---

Bayangin lo buka situs langganan lo tanggal 15 Maret 2027 dan yang muncul bukan halamannya, tapi satu layar peringatan penuh dari Chrome yang bilang sertifikat situs itu tidak dipercaya lagi. Situsnya tidak kena hack, koneksi lo juga tidak bermasalah. Penyebabnya satu, rantai sertifikat situs itu masih nyangkut di kunci CA P-256, dan Chrome sudah memutuskan buat berhenti percaya sama kunci itu mulai hari itu.

Keputusan ini tidak datang tiba tiba. Dalam lima hari, dari 30 November sampai 5 Desember 2026, pemerintah Amerika Serikat, OpenAI, Anthropic, Google, dan Mozilla masing masing mengumumkan langkah yang saling nyambung. Ujungnya satu, enkripsi yang selama ini menjaga internet ternyata punya celah di matematikanya, dan celah itu sudah ada sejak dulu tanpa ada yang sadar.

Artikel ini ngebahas apa yang berubah, siapa bilang apa, dan bagian mana yang masih dirahasiakan. Buat lo yang cuma browsing, kabar baiknya tidak ada yang perlu lo lakukan sekarang. Buat lo yang ngurus situs, tenggatnya sudah jelas dan perintah buat ngeceknya ada di bawah.

## Yang Bakal Lo Lihat di Chrome Mulai 15 Maret 2027

Google mengumumkan lewat blog keamanannya tanggal 3 Desember 2026 kalau mulai 15 Maret 2027, Chrome tidak lagi mempercayai kunci Certification Authority yang memakai ECDSA P-256, atau secp256r1. Situs yang sertifikatnya berantai ke CA P-256 harus punya sertifikat baru supaya tetap dipercaya Chrome secara default. Sertifikat penggantinya harus diterbitkan CA yang tidak memakai kunci ECDSA P-256, idealnya yang sudah sesuai CNSA 1.0.

Setelah tanggal itu, Chrome bakal menampilkan peringatan satu halaman penuh buat pengunjung situs yang sertifikat TLS-nya masih berantai ke CA ECDSA P-256. Google bilang sudah berkomunikasi dengan semua CA yang kuncinya terdampak. Operator situs bisa mengecek apakah ada sertifikat di rantainya yang memakai kunci CA ECDSA P-256, dan kalau ada, mereka harus bekerja sama dengan CA atau penyedia hostingnya buat memasang sertifikat pengganti sebelum 15 Maret 2027.

Google juga mendorong operator situs buat memindahkan kunci server mereka sendiri menjauh dari ECDSA P-256 dan mengadopsi hibrida ML-KEM buat kesepakatan kunci, yaitu X25519MLKEM768, supaya trafik situs mereka aman dari serangan yang mulai muncul. Buat migrasi penuh ke kriptografi pascakuantum, Chrome juga bakal mendukung Merkle Tree Certificates, dan sedang bekerja sama dengan CA supaya ketersediaannya sudah ada di awal tahun depan, sementara pengujian interoperabilitas sudah berjalan.

Skalanya tidak kecil. Menurut snapshot Chrome Root Program tanggal 2 Desember 2026, sekitar 330 sertifikat CA bawahan dan 3 sertifikat root CA, yang tersebar di 8 pemilik CA, memakai kunci P-256. Itu mencakup kira kira 25 persen sertifikat TLS yang belum kedaluwarsa dan dipercaya Chrome. Angka ini dikutip dari Chrome Root Program, bukan hitungan blog ini.

## Lima Hari yang Mengubah Jadwal Enkripsi Internet

| Tanggal | Kejadian |
| --- | --- |
| 30 Nov 2026 | Anthropic merilis empat paper teoretis soal kriptografi lattice |
| 2 Des 2026 | NSA, ONCD, dan CISA menyerukan transisi segera ke kriptografi pascakuantum |
| 3 Des 2026 | Google mengumumkan Chrome berhenti mempercayai kunci CA P-256 mulai 15 Maret 2027 |
| 4 Des 2026 | The Register melaporkan Google dan Mozilla sama sama menjauhi P-256 |
| 5 Des 2026 | OpenAI dan Anthropic merilis pernyataan bersama soal temuan celah enkripsi |

Rangkaian ini berawal dari seruan pemerintah Amerika Serikat. Tanggal 2 Desember 2026, NSA, Office of the National Cyber Director, dan CISA mengeluarkan pernyataan bersama yang menyerukan transisi segera ke kriptografi pascakuantum. NSA menulis kalau sistem keamanan nasional, infrastruktur kritis, dan hampir semua sisi teknologi modern bergantung pada kriptografi buat komunikasi yang aman dan sistem yang terpercaya, dan musuh sudah mengumpulkan informasi terenkripsi buat didekripsi begitu kemampuannya tersedia.

Seruan itu didukung sembilan perusahaan teknologi, yaitu Amazon, Apple, Cloudflare, Google, Meta, Microsoft, dan Oracle, ditambah OpenAI dan Anthropic. Tiga hari kemudian, dua lab AI itu buka suara bersama.

## Siapa Bilang Apa

| Pihak | Yang Dibilang |
| --- | --- |
| NSA, ONCD, dan CISA | Seruan transisi segera ke kriptografi pascakuantum, musuh sudah mengumpulkan data terenkripsi buat didekripsi nanti |
| OpenAI dan Anthropic | Model mereka menemukan celah di matematika kriptografi internet, migrasi sistem sendiri dimajukan ke paruh pertama 2027 |
| Google | Chrome berhenti mempercayai kunci CA P-256 mulai 15 Maret 2027, situs yang rantainya masih P-256 kena peringatan satu halaman penuh |
| Mozilla | Percepat transisi pascakuantum, Firefox sudah melindungi 52 persen handshake TLS dengan enkripsi pascakuantum, tanpa tanggal batas seperti Chrome |

Pernyataan bersama OpenAI dan Anthropic terbit tanggal 5 Desember 2026. Isinya, dalam beberapa bulan terakhir, saat menguji model yang belum dirilis, peneliti Anthropic dan OpenAI secara terpisah menemukan celah di sebagian kriptografi yang melindungi internet. Celahnya ada di matematika yang mendasarinya dan sudah ada sejak dulu. Temuan ini tidak memengaruhi standar pascakuantum NIST dan bukan ancaman langsung buat publik.

Kedua perusahaan bilang mereka segera melaporkan temuan itu ke pemerintah Amerika Serikat dan sudah bekerja sama erat sejak saat itu, termasuk konsultasi soal apa yang diungkapkan dan kapan, sambil menekankan perlunya bergerak dengan bertanggung jawab dan cepat. Pemerintah merujuk penemuan ini dalam pengumumannya tanggal 2 Desember.

Mereka juga mendukung seruan pemerintah buat mempercepat migrasi ke kriptografi pascakuantum, karena standar baru itu memakai prinsip matematika yang berbeda dan tidak punya celah yang sama. Mereka menegaskan temuan ini tidak berhubungan dengan paper lattice Anthropic yang baru baru ini terbit. Migrasi sistem mereka sendiri yang tadinya dijadwalkan beberapa tahun lagi dimajukan ke paruh pertama 2027, dengan sistem kritis selesai lebih dulu.

Akses ke temuan ini dibatasi, pengamanan di sekitar model mereka yang paling mampu diperketat, dan mereka tidak mempublikasikan metode maupun linimasa penemuan persisnya. Kedua perusahaan juga menambah pengaman di sekitar model komersial dan internal mereka supaya tidak dipakai buat mengembangkan serangan baru ke kriptografi yang dipakai luas. Dua perusahaan ini juga sedang jadi sorotan soal batas pretraining model mereka, yang [sudah dibahas terpisah di blog ini](/artikel/openai-perplexity-and-intelligence-batas-pretraining-ai/).

Mozilla merespons dengan caranya sendiri. Lewat blog resminya, Mozilla bilang mereka mempercepat linimasa penyebaran pascakuantum dan mengambil langkah sementara buat melindungi pengguna hari ini, setelah NSA menyarankan transisi segera menyusul penemuan yang memengaruhi keamanan sebagian sistem kriptografi yang dipakai saat ini. Sifat penemuannya sendiri tidak diungkapkan ke Mozilla, tapi yang mereka pahami, ada kemajuan besar dalam kriptanalisis klasik atas setidaknya satu sistem kriptografi kunci publik yang dipakai luas.

Tim kriptografi Mozilla berasumsi setidaknya satu sistem kriptografi asimetris yang dipakai luas kini bisa dijangkau pelaku negara yang punya sumber daya besar. Kemampuan seperti itu, kata mereka, menghadirkan ancaman yang langsung tapi sempit buat target bernilai tinggi. Firefox sendiri sudah mendukung enkripsi pascakuantum di TLS sejak Oktober 2024, dan 52 persen dari semua handshake TLS yang dimulai Firefox sudah terlindungi.

Mozilla sendiri kebanyakan memakai P-384 dan RSA-4096. Kedua algoritma itu tidak diyakini berisiko langsung dari kemajuan terbaru ini, tapi tetap harus dimigrasikan sebagai bagian dari transisi pascakuantum. Bedanya dengan Chrome, Mozilla tidak menetapkan tanggal batas. Mereka masih mengevaluasi langkah sementara buat menjauhi P-256 di Web PKI dan bakal berkoordinasi dengan CA yang terdampak sebelum membagikan rencananya.

## Yang Sudah Pasti dan Yang Masih Ditutup Rapat

Yang sudah pasti itu tanggalnya, tenggatnya, dan siapa yang bergerak. Chrome berhenti percaya P-256 tanggal 15 Maret 2027. OpenAI dan Anthropic memajukan migrasi ke paruh pertama 2027. Mozilla mempercepat transisinya. Pemerintah Amerika Serikat sudah menyerukan transisi segera sejak 2 Desember.

Yang masih ditutup rapat itu justru bagian yang paling bikin penasaran. Tidak satu pun pihak menyebut algoritma mana yang tepatnya lemah. Pernyataan bersama tidak menyebut nama skema, tidak menjelaskan metode, tidak memberi tanggal penemuan, dan tidak ada CVE. The Parameter menulis kalau pernyataan itu tidak menyebut sistem kripto mana yang terdampak, dan tidak satu pun perusahaan yang menamainya. Pertanyaan utamanya masih terbuka, algoritma atau protokol mana yang punya celah, seberapa serius dampaknya dalam praktik, dan kapan detailnya keluar. Sampai lab atau pemerintah bicara lebih banyak, daftar spesifik sistem yang terdampak cuma tebakan.

Jadi jangan salah baca. Artikel ini tidak menulis P-256 sudah bobol, karena tidak ada yang mengonfirmasi itu. Yang benar, P-256 adalah satu satunya algoritma yang secara konkret ditinggalkan Google dan Mozilla sebagai langkah antisipasi, sementara temuan pastinya masih dirahasiakan. Dugaan kalau P-256 adalah yang kena itu dugaan kriptografer, bukan konfirmasi resmi.

Kalau lo nemu klaim di linimasa yang nyebut algoritma tertentu sudah bobol, cek dulu sebelum percaya. [Cara ngecek klaim AI satu per satu sudah pernah dibahas di blog ini](/artikel/cara-cek-jawaban-ai-halusinasi-klaim-per-klaim/).

Di luar browser, dampaknya merembet ke kripto. Menurut The Block, sembilan pengembang Bitcoin menargetkan draf Bitcoin Improvement Proposal buat tanda tangan tahan kuantum pada akhir Januari 2027.

## Ini Bukan Lanjutan Paper Lattice 30 November

Buat lo yang sempat baca [artikel blog ini tanggal 1 Desember soal Claude dan celah enkripsi kuantum](/artikel/anthropic-claude-celah-enkripsi-kuantum-ml-kem-ml-dsa/), penting buat ngebedain dua cerita ini. Tanggal 30 November 2026, Anthropic merilis empat paper teoretis soal kriptografi lattice, yaitu serangan kuantum terhadap ML-KEM dan ML-DSA, dan pernyataan bersama tanggal 5 Desember menegaskan temuan baru ini tidak berhubungan dengan paper lattice itu. Paper lattice membahas serangan kuantum yang secara teori bisa menyerang standar pascakuantum, sementara temuan baru ini soal kelemahan di matematika yang sudah ada sejak dulu dan ditemukan model AI yang belum dirilis. Dua cerita yang beda, dua linimasa yang beda, dan jangan dicampur.

## Cek Rantai Sertifikat Situs Lo Sendiri

Buat lo yang ngurus situs, perintah di bawah ini bisa lo pakai buat ngecek rantai sertifikat lo sendiri. Perintah ini panduan buat pembaca, bukan hasil uji tim, karena uji langsung dari mesin tim gagal, egress gateway memblokir koneksi TLS langsung, bukan karena perintahnya salah.

```bash
openssl s_client -connect example.com:443 -showcerts
```

Ganti example.com dengan domain lo, lalu periksa apakah ada sertifikat CA di atas sertifikat situs yang memakai kurva prime256v1. Kalau ada, kerja sama dengan CA atau penyedia hosting lo buat memasang sertifikat pengganti sebelum 15 Maret 2027. Google juga menyarankan operator situs memindahkan kunci server mereka sendiri menjauh dari ECDSA P-256 dan mengadopsi hibrida X25519MLKEM768.

## Buat Lo yang Cuma Browsing, Santai Dulu

Buat lo yang cuma buka situs sehari hari, tidak ada yang perlu lo lakukan sekarang. Pernyataan bersama OpenAI dan Anthropic bilang temuan ini bukan ancaman langsung buat publik, dan yang kena dampak langsung itu operator situs serta CA, bukan pengunjung biasa. Kalau tanggal 15 Maret 2027 nanti lo ketemu layar peringatan penuh di satu situs, lo sekarang sudah tahu artinya, sertifikat situs itu belum diganti, bukan koneksi lo yang rusak.

Buat lo yang ngurus situs, tenggatnya tinggal tiga bulan lebih sedikit. Cek rantai sertifikat lo hari ini, dan kalau masih ada P-256 di atas sertifikat situs lo, urus penggantinya dari sekarang, jangan tunggu minggu terakhir.

## Sumber

- [Anthropic, Joint statement on cryptography, 5 Desember 2026](https://www.anthropic.com/news/joint-statement-cryptography)
- [Google, Keeping HTTPS connections safe in Chrome, 3 Desember 2026](https://blog.google/security/keeping-https-connections-safe-in-chrome/)
- [Mozilla, Accelerating our post-quantum transition, Desember 2026](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)
- [Engadget, OpenAI and Anthropic confirm their models found weaknesses in the internet's encryption, 5 Desember 2026](https://www.engadget.com/2337128/openai-and-anthropic-confirm-their-models-found-weaknesses-in-the-internets-encryption/)
- [The Register, Google, Mozilla kicking out P-256 in wake of mystery cryptographic algo weakness, 4 Desember 2026](https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707)
- [Reuters, OpenAI, Anthropic speed up efforts to prevent cryptography attacks, 5 Desember 2026](https://www.reuters.com/technology/openai-anthropic-speed-up-efforts-prevent-cryptography-attacks-2026-12-05/)
- [The Parameter, OpenAI, Anthropic cryptography weaknesses, 5 Desember 2026](https://theparameter.ai/a/openai-anthropic-cryptography-weaknesses/)
- [dev.to, Chrome's 2027 P-256 CA change and how to check your site](https://dev.to/mingmingcodes/chromes-2027-p-256-ca-change-and-how-to-check-your-site-282m)
- [The Block, OpenAI, Anthropic say their AI models found weaknesses in internet cryptography, 5 Desember 2026](https://www.theblock.co/news/ecosystems/2026-12-05-openai-anthropic-say-their-ai-models-found-weaknesses-in-internet-cryptography-as-binance-river-move-coins-450786)

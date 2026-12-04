---
title: "n8n Self-Hosted, Automasi Kerja Gratis Tanpa Batas Eksekusi"
description: "n8n self-hosted gratis tanpa batas eksekusi yang ditegakkan. Cara instal satu perintah dan Docker Compose, plus hitung-hitungan jujur 20 Euro lawan 0 Euro."
category: teknologi
tags: ["n8n", "automasi", "self-hosted", "gratis", "workflow", "docker"]
author: xdirga
publishedAt: "2026-12-04T07:31:00+07:00"
status: published
featured: false
trending: false
cover: /covers/n8n-self-hosted-automasi-kerja-gratis-tanpa-batas-eksekusi.jpg
coverAlt: "Ilustrasi alur automasi workflow berupa kotak-kotak aplikasi bercahaya magenta dan cyan yang terhubung panah di atas latar gelap, tanpa teks dan tanpa karakter"
---

Lo pernah ngerasain workflow yang awalnya jalan mulus lalu tagihannya pelan pelan naik sendiri. Workflow nya tidak berubah, isinya tetap sama, tapi karena makin sering jalan, makin mahal juga bayarnya. Itu rasa sakit yang paling sering dirasain orang yang automasinya nempel di layanan Cloud. Dan itu alasan kenapa banyak orang akhirnya pindah ke self hosted.

n8n itu alat buat nyambungin aplikasi jadi satu alur kerja yang jalan sendiri. Seribu lebih integrasi bawaan sudah tersedia, dan kalau node bawaan kurang, lo masih bisa nyelipin JavaScript atau Python. Yang jarang dibahas tuntas, versi self hosted nya gratis dan tidak ada batas eksekusi yang ditegakkan. Nah, artikel ini ngebahas sisi itu. Dari lisensinya yang jujur sampai perintah instalasi yang bisa lo salin langsung.

## Tagihan Cloud yang Membengkak Tanpa Lo Sadari

n8n Cloud menghitung tagihan per eksekusi workflow penuh, bukan per langkah di dalamnya. Workflow dengan 20 langkah dihitung sama dengan workflow 5 langkah kalau keduanya jalan dari awal sampai akhir. Kedengeran adil di awal. Tapi begitu workflow lo makin sering jalan, angka eksekusinya ikut lari.

Per 4 Desember 2026, halaman pricing n8n menulis harga dalam Euro dengan tagihan tahunan. Starter 20 Euro per bulan untuk 2.500 eksekusi per bulan, Pro 50 Euro per bulan untuk 10.000 eksekusi per bulan, dan Business 667 Euro per bulan untuk 40.000 eksekusi per bulan. Business ini khusus self hosted. Angka Pro yang dipakai di sini 10.000 karena dua sumber resmi n8n sepakat di angka itu, halaman perbandingan resmi dan Help Center n8n. Ada label hemat 17 persen untuk penagihan tahunan. Buat yang mau coba dulu, n8n Cloud punya free trial 14 hari dengan fitur Pro dan tanpa kartu kredit.

Kalau lo baru belajar dan workflow lo masih jarang jalan, Starter mungkin cukup. Masalahnya, automasi yang bagus itu justru yang makin sering jalan. Dan di situlah tagihan Cloud mulai terasa. Kalau lo sudah pernah main automasi tanpa coding, rasanya mirip dengan yang dibahas di artikel [Otomatisasi Tugas Berulang Tanpa Coding Pakai Zapier Gratis](/artikel/otomatisasi-tugas-berulang-tanpa-coding-zapier-gratis/), bedanya di sini lo yang pegang servernya.

## Gratisnya Sampai Mana dan Apa Artinya Buat Lo

Semua instalasi self hosted n8n memakai produk inti yang sama. Tanpa license key, n8n jalan sebagai Community Edition, edisi gratis untuk self hosting. Lo tidak perlu daftar apa apa buat mulai, instal lalu jalan.

Tapi ada satu hal yang wajib dilurusin dari awal. n8n itu source available, bukan open source murni. Kode utamanya dirilis di bawah Sustainable Use License v1.0, lisensi fair code. Lisensi ini mengizinkan lo memakai dan mengubah software hanya untuk keperluan bisnis internal lo sendiri atau untuk pemakaian pribadi dan nonkomersial. Lo boleh membagikannya ke orang lain hanya kalau gratis dan untuk tujuan nonkomersial. File Enterprise Edition secara eksplisit tidak termasuk dalam lisensi ini.

Jadi kalau lo pakai n8n buat automasi kerja lo sendiri, buat bisnis lo, atau buat belajar di rumah, lo aman di jalur gratis ini. Yang tidak boleh adalah mengambil kode ini lalu menjualnya lagi sebagai layanan ke orang lain. Jujur soal ini penting, karena banyak tulisan di luar sana yang nyebut n8n open source begitu saja tanpa kualifikasi, padahal lisensinya punya batas yang jelas.

Satu hal lagi yang bikin Community Edition menarik, lo bisa mendaftarkannya gratis dengan email dan dapat license key gratis yang membuka folder buat merapikan workflow, debug in editor, dan custom execution data. Tetap gratis, cuma perlu daftar.

## Satu Perintah dan n8n Jalan

Buat yang mau langsung coba, jalur paling gampang sekarang adalah one line setup. Syaratnya cuma satu, Docker sudah terpasang. Di Linux atau macOS langsung jalan, di Windows lewat WSL. Satu perintah, n8n langsung jalan di komputer lo.

```bash
curl -fsSL https://get.n8n.io | sh
```

Selesai jalanin perintah itu, buka alamat berikut di browser. n8n sudah menunggu lo.

```text
http://localhost:5678
```

Buat upgrade ke versi baru, perintahnya hampir sama.

```bash
curl -fsSL https://get.n8n.io | sh -s -- --upgrade
```

Perintah ini menggantikan cara lama yang sudah tidak berlaku. Dulu orang instal lewat npm, tapi mulai n8n 3.0 paketnya tidak lagi diterbitkan ke npm. Paket `n8n` di npm mentok di rilis 2.x terakhir, jadi kalau lo masih nemu tutorial yang nyuruh instal lewat npm, tutorial itu sudah kedaluwarsa. Jalur yang berlaku sekarang adalah one line setup atau instalasi berbasis Docker.

## Kalau Mau Serius, Pakai Docker Compose

One line setup enak buat coba coba. Tapi kalau lo mau setup yang lebih rapi dan tahan lama, docs merekomendasikan Docker Compose. Isinya multi container, n8n plus sandbox n8n Assistant plus SearXNG. Lo butuh Docker Engine dan Docker Compose v2. Cek dulu dengan `docker compose version`.

```bash
docker compose up -d
```

Perintah itu yang menjalankan semuanya. Setelah itu buka alamat lokal yang sama di browser seperti biasa.

Soal jalur ini, ada dua hal yang perlu lo tahu dari docs. Tidak ada layanan database terpisah di setup ini, jadi n8n memakai database SQLite bawaan. Data lo disimpan di volume `n8n-data`, termasuk database dan encryption key n8n, jadi data lo selamat dari restart dan pembuatan ulang container. Terus soal SQLite sendiri, dia cukup buat coba coba. Tapi untuk instance produksi yang melayani lebih dari segelintir pengguna atau workflow yang jalan sepanjang waktu, docs menyarankan ganti ke Postgres.

## Hitung Hitungan Jujur, 20 Euro Lawan Nol Euro

Ini bagian yang paling sering ditanyain. Berapa hematnya self hosted dibanding Cloud. Semua angka di tabel ini diambil dari halaman resmi n8n per 4 Desember 2026.

| Paket | Harga per bulan | Jatah eksekusi |
| --- | --- | --- |
| Cloud Starter | 20 Euro | 2.500 per bulan |
| Cloud Pro | 50 Euro | 10.000 per bulan |
| Cloud Business | 667 Euro | 40.000 per bulan |
| Self hosted Community | 0 Euro lisensi | Tidak ada batas yang ditegakkan |

Di self hosted, tidak ada tagihan per eksekusi dan tidak ada biaya lisensi. Yang lo bayar cuma servernya. Batasnya bukan kuota dari n8n, tapi kapasitas server lo sendiri, CPU, RAM, dan storage. Itu kata forum resmi n8n, dan halaman pricing pun tidak menulis kuota eksekusi apa pun untuk Community Edition. Perlu dicatat jujur, halaman dokumentasi resmi n8n tidak memuat kalimat jaminan unlimited untuk Community Edition. Yang ada adalah tidak adanya batas yang ditegakkan, jadi batasnya benar benar ada di tangan lo dan server lo.

Hitung hitungan kasarnya gampang. Starter 20 Euro per bulan cuma memberi 2.500 eksekusi. Begitu workflow lo jalan 2.501 kali dalam sebulan, lo harus naik ke Pro 50 Euro per bulan. Di self hosted, eksekusi ke 2.501 dan ke 25.001 biayanya sama. Nol Euro buat lisensi. Selisihnya makin besar begitu volume eksekusi lo naik. Satu hal yang tidak bisa artikel ini tulis, harga VPS. Riset ini tidak membuka halaman harga penyedia VPS mana pun, jadi kalimat yang jujur cuma satu. Self hosted itu bayar server saja, tanpa angka VPS yang dikarang.

Sebagai catatan wilayah, halaman perbandingan resmi n8n menulis angka dalam dolar, kemungkinan tampilannya menyesuaikan wilayah pengunjung. Harga utama di artikel ini tetap Euro dari halaman pricing.

Sekadar gambaran seberapa besar alat ini, halaman pricing n8n menampilkan lebih dari 213 ribu bintang GitHub per Desember 2026. Soal kemampuan, n8n menyediakan 1.000 lebih integrasi bawaan. Ada Code node buat JavaScript atau Python, dan HTTP Request node buat manggil REST API langsung kalau tidak ada integrasi khusus.

## Yang Tidak Lo Dapat di Versi Gratis

Community Edition berisi hampir seluruh fitur n8n, tapi ada daftar fitur yang memang disimpan buat paket Business dan Enterprise. Lo perlu tahu ini dari awal supaya tidak kaget di tengah jalan.

Yang tidak ada di Community Edition antara lain custom variables, environments, external secrets, external storage buat binary data, log streaming, multi main mode, team projects, SSO lewat SAML OIDC dan LDAP, sharing workflow dan credential antar pengguna, serta version control Git. Queue mode tetap termasuk di Community, yang tidak ada hanya multi main mode. Logging standar juga tetap ada, yang tidak ada hanya log streaming ke sistem eksternal.

Buat pemakaian sendiri atau tim kecil, daftar ini jarang jadi penghalang. Yang paling terasa biasanya cuma sharing workflow dan credential antar pengguna, karena di Community hanya pemilik instance dan pembuat workflow yang bisa mengaksesnya. Kalau lo kerja sendiri, itu bukan masalah sama sekali. Kalau lo kerja dalam tim yang butuh berbagi workflow, di situlah Cloud atau paket Business mulai masuk akal. Dan kalau workflow lo melibatkan agen AI, penjelasan soal cara kerja agen di artikel [Apa Itu Agen AI dan Cara Kerjanya](/artikel/apa-itu-agen-ai/) bisa bantu lo ngebayangin alur yang mau lo bangun di n8n.

## Servernya Butuh Apa dan Apa yang Harus Lo Jaga

Panduan Docker Compose resmi mensyaratkan minimal RAM 4 GB dan 2 vCPU. Angka itu buat setup lengkap termasuk sandbox n8n Assistant yang memakai Docker in Docker dan butuh headroom lebih. Halaman production requirements sendiri tidak memberi angka RAM atau CPU, jadi 4 GB dan 2 vCPU ini adalah titik awal aman menurut docs, bukan angka minimum mutlak buat semua setup n8n.

Buat produksi, docs menyarankan host Linux 64 bit dan Postgres sebagai database. Ada satu peringatan yang tidak boleh dilewatin, jangan expose proses n8n langsung ke internet. Taruh reverse proxy atau load balancer di depannya. Ini soal keamanan dasar, dan ini juga bagian dari harga self hosted yang tidak kelihatan di tabel, lo yang pegang tanggung jawab servernya.

Prinsipnya sama kayak yang dibahas di artikel [Ollama, Jalankan AI Gratis di Laptop Lo Tanpa API Key](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/). Bedanya, di sana model AI yang jalan lokal, di sini mesin automasinya yang jalan di server lo.

## Langkah Lo Berikutnya

Mulai dari one line setup di komputer lo hari ini. Pasang, buka alamat lokalnya, lalu pindahin satu workflow kecil yang selama ini lo kerjain manual. Misalnya mindahin data dari email ke spreadsheet, atau ngirim ringkasan harian ke chat tim lo. Biarin jalan seminggu, terus lihat berapa kali workflow itu jalan. Angka itu yang nanti jadi bahan lo mutusin. Tetap di laptop, pindah ke server, atau balik ke Cloud karena lo memang tidak mau urus server. Yang jelas, keputusannya nanti lo ambil dari angka pemakaian lo sendiri, bukan dari kata orang.

## Sumber

- [n8n Pricing](https://n8n.io/pricing)
- [n8n Installation Docs](https://docs.n8n.io/hosting/installation/)
- [n8n One Line Setup](https://docs.n8n.io/deploy/host-n8n/install-options/one-line-setup.md)
- [n8n Install Using Docker Compose](https://docs.n8n.io/deploy/host-n8n/install-options/install-using-docker-compose.md)
- [n8n Install with Docker](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker.md)
- [n8n Install with npm](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-npm.md)
- [n8n Production Requirements](https://docs.n8n.io/deploy/host-n8n/install-options/production-requirements.md)
- [n8n Community Edition Features](https://docs.n8n.io/hosting/community-edition-features/)
- [Choose How to Use n8n](https://docs.n8n.io/choose-how-to-use-n8n/)
- [n8n vs Azure Logic Apps](https://n8n.io/vs/azure-logic-apps/)
- [n8n Help Center, Can You Reset My Executions](https://support.n8n.io/article/can-you-reset-my-executions)
- [n8n LICENSE.md, Sustainable Use License v1.0](https://raw.githubusercontent.com/n8n-io/n8n/master/LICENSE.md)
- [n8n Forum, Going Over Execution Limit Self Hosted](https://community.n8n.io/t/going-over-execution-limit-self-hosted/216589)
- [n8n Forum, Limitations on Simultaneous Executions](https://community.n8n.io/t/are-there-limitations-on-simultaneous-executions-within-the-same-workflow/215333/3)

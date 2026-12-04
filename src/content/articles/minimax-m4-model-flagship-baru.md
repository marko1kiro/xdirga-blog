---
title: "MiniMax M4 Rilis, 2,74 Triliun Parameter Buat Coding"
seoTitle: "MiniMax M4 Rilis, 2,74 Triliun Parameter Buat Coding"
seoDescription: "MiniMax M4 rilis 3 Desember 2026, model 2,74 triliun parameter, context 1 juta token, dan harga API mulai $0,80 per 1 juta token. Bobotnya belum bisa diunduh."
description: "MiniMax M4 rilis 3 Desember 2026, model 2,74 triliun parameter, context 1 juta token, dan harga API mulai $0,80 per 1 juta token. Bobotnya belum bisa diunduh."
category: berita
tags: ["MiniMax M4", "MiniMax", "Model AI", "Coding AI", "Agen AI", "Open Weight", "Berita"]
author: xdirga
publishedAt: 2026-12-04T12:45:00+07:00
status: published
featured: false
trending: false
cover: /covers/minimax-m4-model-flagship-baru.jpg
coverAlt: "Ilustrasi abstrak jaringan neural dan sirkuit dengan simpul magenta dan garis cyan di atas latar putih teal terang, tanpa teks dan tanpa karakter"
---

Coding bareng AI sekarang sudah biasa. Lo kasih tugas, model nulis kode, lo review, selesai. Yang masih jadi ganjalan justru dua hal yang kedengeran sepele. Seberapa lama model bisa tetap nyambung saat tugasnya makin panjang, dan berapa tagihan yang muncul di akhir bulan.

MiniMax coba jawab dua ganjalan itu sekaligus lewat M4, model flagship terbaru mereka yang diumumkan 3 Desember 2026 malam waktu Shanghai, atau 22.15 WIB. MiniMax sendiri menyebut M4 sebagai model paling pintar yang pernah mereka latih. Angka yang mereka bawa memang besar. Total 2,74 triliun parameter, 66 miliar di antaranya aktif per token, dan context window 1 juta token.

## Angka Besarnya Dulu, Biar Kebayang

Angka 2,74 triliun itu total parameternya. Yang aktif buat tiap token cuma 66 miliar, sisanya standby dan baru dipanggil kalau relevan. Arsitektur seperti ini disebut Mixture of Experts, dan triknya memang di situ. Model bisa menyimpan pengetahuan yang sangat luas tanpa harus menyalakan semuanya setiap kali menjawab.

[Context window](/artikel/token-context-window-kenapa-chat-ai-tiba-tiba-lupa/) 1 juta token juga ada gunanya. Dengan jendela sebesar itu, lo bisa memasukkan codebase yang besar ke dalam satu percakapan dan model tetap punya pegangan soal konteksnya. Buat kerja agen yang jalan lama dan berlapis lapis, ini bagian yang paling terasa bedanya.

M4 juga dirancang multimodal sejak awal, bukan model teks yang ditempeli kemampuan lain belakangan. MiniMax mengarahkan M4 buat coding, pengetahuan domain, desain chip, keuangan dan bisnis, desain termasuk pemodelan 3D, gaming, dan produksi video, sampai computer use, alias model yang mengoperasikan komputer langsung. Klaim mereka, di sebagian besar tugas yang mereka amati, M4 sudah berada di barisan terdepan di antara model China dan model open source.

## Kenapa M4 Bisa Cepat di Chip yang Lebih Lemah

Bagian paling menarik dari pengumuman ini bukan angkanya, tapi cara MiniMax mencapai angka itu. Seluruh 68 attention layer M4 memakai mekanisme sparse attention baru mereka yang bernama MSA2. Hasilnya, kebutuhan KV cache per token turun 4 kali dibanding versi sebelumnya, throughput prefilling naik 4,48 kali, dan throughput decoding naik 8 kali. Itu klaim MiniMax sendiri dari blog resminya.

Ada satu lagi komponen yang ikut main, namanya MFlashKV. Cara kerjanya, sebagian besar KV cache dipindah ke SSD saat decoding berjalan, dan yang tinggal di memori HBM cuma blok blok yang sedang panas dipakai beserta indeksnya. Jadi beban memori berkurang tanpa harus mengorbankan kecepatan terlalu banyak.

Desain ini dibuat supaya M4 bisa jalan maksimal di chip domestik China, termasuk Huawei 950DT dan T-Head Zhenwu M890 SuperNode. MiniMax bahkan berani membandingkan langsung. Di kecepatan output 100 token per detik, M4 yang jalan di Huawei 950DT diklaim memberi throughput 3 kali lipat dibanding Kimi K3.1 yang jalan di Nvidia GB300, padahal 950DT cuma punya 50 persen kapasitas HBM dan 13 persen komputasi GB300. Data benchmark Kimi itu dikutip dari SemiAnalysis. Sekali lagi, ini klaim MiniMax, dan belum ada pengujian independen yang bisa membuktikannya karena bobot M4 belum rilis.

## Harga API, Hitung Hitungan Kasarnya

Buat lo yang mau langsung pakai, M4 sudah tersedia hari ini lewat API. Harganya begini.

| Jenis token | Harga per 1 juta token |
| --- | --- |
| Input | $0,80 |
| Output | $3,10 |
| Input cache | $0,05 |

Biar kebayang, ambil contoh sesi coding yang memakai 200 ribu token input dan 50 ribu token output. Inputnya kena $0,16, outputnya kena $0,155, totalnya sekitar $0,32. Kalau sebagian besar input lo masuk cache, biayanya turun jauh lagi karena token cache cuma $0,05 per 1 juta token. MiniMax memosisikan harga ini sebagai yang paling kompetitif di kelas flagship, dan angka di atas memang kelihatan agresif buat model sebesar ini. Tapi ingat, murah di atas kertas belum tentu murah di pemakaian lo, tergantung seberapa boros model itu memakai token buat menyelesaikan tugas yang sama.

## Bukti Kerja Nyata, Browser dari Nol dalam 24 Jam

MiniMax tidak cuma pamer angka. Mereka ngasih satu showcase yang susah dilupakan. M4 dikasih waktu 24 jam dan satu direktori kosong, lalu diminta membangun browser desktop grafis dari nol tanpa Chromium, WebKit, Gecko, V8, atau engine lain yang sudah ada.

Hasilnya, M4 bekerja terus menerus lewat lebih dari 4.000 pemanggilan tool, memeriksa dan memperbaiki hasil kerjanya sendiri dengan melihat output render yang dihasilkannya, dan menulis 120.000 baris kode Rust murni. Ini showcase dari MiniMax sendiri, jadi wajar kalau mereka memilih tugas yang paling menguntungkan buat modelnya. Tapi sebagai gambaran kemampuan kerja agen jangka panjang, contoh ini jauh lebih jujur daripada sekadar angka benchmark. Lo bisa lihat sendiri seberapa jauh model bisa jalan tanpa campur tangan manusia sebelum hasilnya berantakan atau mentok.

## 27 dari 30 Benchmark, Tapi Baca Dulu Catatannya

Soal benchmark, MiniMax mengklaim M4 menempati posisi pertama di 27 dari 30 benchmark di antara model terbuka, dengan Kimi K3.1 Pro, DeepSeek V4.1 Flash, dan GLM 5.3 sebagai pembandingnya. Angka ini berasal dari technical report MiniMax sendiri.

Catatan pentingnya begini. Karena bobot M4 belum dirilis, belum ada pihak independen yang bisa menjalankan benchmark yang sama dan memeriksa apakah hasilnya cocok. Jadi angka 27 dari 30 itu tetap klaim vendor sampai ada pihak independen yang bisa ngecek sendiri. Benchmark tetap berguna buat melihat di mana MiniMax merasa percaya diri, tapi keputusan lo sebaiknya datang dari percobaan langsung.

## Bobotnya Belum Bisa Diunduh

Bagian ini yang paling sering bikin salah paham. M4 disebut sebagai model open weight, tapi bobotnya belum rilis. MiniMax bilang bobot akan dibuka setelah evaluasi keamanan internal dan pihak ketiga selesai, dan mereka berharap proses itu kelar dalam beberapa minggu ke depan. Repo GitHub MiniMax sudah ada, dan README di sana menulis bobot akan segera dirilis. Sampai tulisan ini dibuat, yang tersedia baru janjinya.

Artinya, buat sekarang M4 cuma bisa dipakai lewat jalur resmi. Tiga jalurnya adalah API, M Plan, dan MiniMax Code. Kalau rencana lo adalah mengunduh bobot dan menjalankannya di hardware sendiri, rencana itu masih harus nunggu. Sisi baiknya, janji open weight ini datang bareng repo dan tanggal yang jelas.

## Kalau Lo Mau Nyoba, Ini Jalurnya

Jalur paling cepat adalah API di platform MiniMax, atau MiniMax Code kalau kebutuhan lo memang coding dan kerja agen. Angka $0,80 per 1 juta token input memang kelihatan murah, tapi hemat atau tidaknya baru ketahuan di tagihan akhir bulan. Kalau M4 menyelesaikan satu [tugas coding](/artikel/ai-coding-gratis-copilot-cursor-codex/) dengan token yang hemat, selisih harga itu langsung terasa di kantong. Kalau sebaliknya, token yang membengkak bisa menghabiskan selisih harga itu sebelum lo sadar. Jadi sebelum isi saldo besar, coba dulu dengan satu sesi kerja biasa dan lihat berapa token yang benar-benar kepakai buat tugas yang selesai dengan baik.

Kalau lo lebih tertarik menunggu bobotnya, pantau repo GitHub MiniMax dan pengumuman resminya dalam beberapa minggu ke depan. Begitu bobot rilis, barulah pengujian independen bisa dimulai dan klaim benchmark serta throughput di atas bisa dicek satu per satu. Buat perbandingan, lo bisa baca dulu seperti apa rasanya model open weight yang bobotnya memang sudah bisa diunduh hari ini, di artikel [Amazon Ergo](/artikel/amazon-ergo-model-ai-open-weights-gratis/).

## Sumber

- [MiniMax, MiniMax M4, 3 Desember 2026](https://minimax.io/blog/m4)
- [TSN Media, MiniMax M4](https://tsnmedia.org/minimax-m4/)
- [AI Weekly, MiniMax posts M4 repo for 2.74T parameter MoE weights pending](https://aiweekly.co/alerts/minimax-posts-m4-repo-for-274t-parameter-moe-weights-pending)
- [dev.to, MiniMax M4 is officially live, what is confirmed, how to call it, and what still is not out](https://dev.to/sandbaseai/minimax-m4-is-officially-live-whats-confirmed-how-to-call-it-and-what-still-isnt-out-9gf)
- [NeuroHive, MiniMax M4 open weight MoE model benchmarks](https://neurohive.io/en/news/minimax-m4-open-weight-moe-model-benchmarks/)

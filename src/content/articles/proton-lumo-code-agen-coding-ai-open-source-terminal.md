---
title: "Lumo Code Proton, Coding AI Terminal dengan Privasi Swiss"
seoTitle: "Lumo Code Proton, Agen Coding AI Open Source"
seoDescription: "Proton merilis Lumo Code pada 10 Desember 2026, agen coding AI open source di terminal dengan server Swiss dan Lumo API, ini yang perlu lo tahu sebelum nyoba."
description: "Proton meluncurkan Lumo Code pada 10 Desember 2026, agen coding AI open source yang jalan di terminal dan menjanjikan privasi lewat server di Swiss dan Uni Eropa, lengkap dengan Lumo API dan paket baru."
category: berita
tags: ["Lumo Code", "Proton", "Agen Coding AI", "Open Source", "Privasi", "Berita"]
author: xdirga
publishedAt: 2026-12-11T12:50:00+07:00
status: published
featured: false
trending: false
cover: /covers/proton-lumo-code-agen-coding-ai-open-source-terminal.jpg
coverAlt: "Ilustrasi abstrak jendela terminal dan alur kode magenta dan cyan di atas latar teal gelap, tanpa teks dan tanpa karakter"
---

Kode yang lo tulis buat kerjaan itu aset. Sekali lo kirim ke layanan AI di server orang lain, lo sudah tidak bisa mengontrol ke mana salinannya pergi, disimpan berapa lama, atau dipakai buat apa. Rasa tidak nyaman itu yang bikin banyak developer menahan diri pakai agen coding, padahal alatnya sendiri sudah sangat membantu. Proton membaca celah itu dan masuk dengan jawaban mereka sendiri.

Pada 10 Desember 2026, perusahaan Swiss di balik Proton Mail dan Proton VPN ini memperkenalkan Lumo Code, agen coding AI open source yang jalan di terminal, bersama Lumo API. Kalau lo selama ini kenal Proton dari email dan VPN yang mengedepankan privasi, Lumo Code adalah langkah mereka membawa janji yang sama ke dunia coding. Bedanya, janji kali ini datang dengan beberapa catatan kecil yang layak lo baca sampai habis.

## Agen Coding yang Tinggal di Terminal Lo

Lumo Code bekerja langsung di proyek lo. Lo buka folder proyek, jelaskan apa yang mau dibangun atau diubah, lalu agen ini membaca file yang relevan, mengeditnya, menjalankan perintah dan tes, dan menunjukkan tiap perubahan buat lo review. Semua itu terjadi di terminal, tanpa editor khusus, di macOS, Windows, dan Linux.

Yang menarik, agen ini tidak bebas berkeliaran di komputer lo. Proton membatasi akses baca dan tulisnya hanya di dalam folder proyek tempat lo menjalankannya. Kontrol izinnya juga berlapis. Lo bisa menjelajah dulu di Plan mode yang hanya baca, menyetujui perubahan satu per satu saat agen bekerja, atau mengizinkan edit tanpa persetujuan tiap langkah kalau lo sudah percaya dengan arahnya.

Buat yang sudah terbiasa kerja dengan agen coding lain, beberapa fitur di Lumo Code bakal terasa familiar. Ia membaca instruksi dari `AGENTS.md`, atau `CLAUDE.md` kalau itu yang sudah dipakai proyek lo, menyimpan catatan proyek di memory file, dan memuat Skills saat tugasnya butuh. Review kode sudah dibangun ke dalam antarmukanya. Lo bisa menekan Ctrl+R buat melihat semua yang diubah sesi itu, file per file, dalam diff yang bisa dibaca berdampingan. Kalau lo mau membandingkan dengan agen coding lain yang sudah lebih dulu ada, baca juga [AI Coding Gratis, Copilot, Cursor, dan Codex](/artikel/ai-coding-gratis-copilot-cursor-codex/).

Lumo Code juga terhubung ke alat di sekitar kode lo lewat MCP. Lo bisa memintanya membaca tiket Jira, mencari pesan Slack, atau mengecek Proton Mail selagi bekerja. Layanan yang sudah disiapkan antara lain Slack, Atlassian, GitHub, Sentry, dan Proton Mail, dan lo bisa menambahkan server MCP sendiri. Buat yang pakai Zed, Lumo Code bisa berperan sebagai agen coding di editor itu lewat Agent Client Protocol, dengan permission, memory, dan pengaturan privasi yang sama.

## Modelnya Bisa Lo Ganti, Termasuk yang Jalan Lokal

Model default Lumo Code adalah Lumo 2.0 Max. Tapi lo tidak dikunci ke model itu. Agen ini juga bisa terhubung ke model dari Anthropic dan OpenAI, atau menjalankan model lokal lewat Ollama dan LM Studio. Permintaan yang dikirim ke provider lain mengikuti kebijakan data provider tersebut, jadi privasi ekstra Proton hanya berlaku penuh saat lo memakai model Lumo sendiri.

Opsi model lokal ini yang paling menarik buat lo yang benar-benar tidak mau kode keluar dari mesin. Menurut pengujian ComputingForGeeks yang terbit 11 Desember 2026, Lumo Code bisa jalan dengan model lokal Ollama tanpa akun Proton sama sekali. Dalam pengujian itu, sebuah agen berbasis model qwen3-coder menulis, menjalankan, dan meloloskan unit test sungguhan sementara perintah `lumo whoami` masih menunjukkan status belum masuk. Itu hasil pengujian satu media independen, bukan pernyataan resmi Proton, dan panduan resmi Proton sendiri menyebut masuk tetap berlaku buat provider lain kecuali provider `mock`. Tapi arahnya jelas. Kalau lo mau menyiapkan model lokal dulu sebelum nyoba, panduan [Ollama di laptop lo sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) bisa jadi titik awal.

## Privasi Jadi Jualan Utama, dan Ini Batasnya

Di sinilah Proton membedakan Lumo Code dari agen coding lain. Perusahaannya berbasis di Swiss dan infrastrukturnya berjalan di Swiss dan Uni Eropa, di bawah perlindungan hukum privasi Eropa. Saat lo memakai model Lumo, tiap permintaan dienkripsi di komputer lo sebelum sampai ke server inferensi mereka, termasuk pesan, kode yang dibaca agen, tool call beserta hasilnya, dan gambar. Server inferensi tidak menyimpan log, dan permintaan lo tidak pernah dipakai buat melatih model. Sesi coding yang tersimpan ke akun Lumo memakai zero access encryption, jadi Proton sendiri pun tidak bisa membacanya.

Ada juga privacy mode opsional. Mode ini mengganti alamat email, nomor telepon, nomor kartu, API key, dan istilah apa pun yang lo tentukan dengan placeholder sebelum permintaan meninggalkan komputer lo, lalu mengembalikannya di jawaban. Privacy mode ini juga bekerja dengan provider model lain, walau kebijakan pemrosesan provider itu tetap berlaku atas data yang lo kirim.

Tapi janji privasi ini punya batas yang Proton sendiri tidak sembunyikan, dan lo perlu tahu sebelum percaya penuh. Inferensi yang dihosting bukan end to end encrypted, karena model memang harus membaca permintaan lo buat menjawabnya. Dua media independen yang mengutip panduan teknis Proton sama-sama menegaskan hal ini. Selain itu, file sesi dan salinan file sebelum diubah tersimpan sebagai plaintext di komputer lo dan hanya dilindungi izin file lokal. Jadi privasi Lumo Code kuat di jalur pengiriman dan penyimpanan akun, tapi bukan berarti tidak ada jejak sama sekali di mesin lo. Buat gambaran yang lebih luas soal data apa saja yang sebaiknya tidak lo kirim ke AI apa pun, baca juga [Aman Pakai AI Gratis, Data Jangan Asal Upload](/artikel/aman-pakai-ai-gratis-data-jangan-upload/).

Satu hal lagi yang jujur perlu disebut. Setiap sesi menyimpan signed activity record, semacam jejak aktivitas yang ditandatangani. Lo bisa menjalankan perintah berikut buat memeriksa apakah rekaman itu belum diubah dan file masih cocok dengan yang ditinggalkan Lumo.

```bash
lumo verify
```

## Berapa Biayanya

Lumo Code sendiri gratis diinstal, tapi ia butuh API key buat bekerja. Lo bisa membawa key sendiri dari provider yang didukung, memakai key Lumo, atau menunjuk model lokal. Akses Lumo API termasuk dalam paket Lumo Ultra dan Proton Visionary buat personal, serta Lumo Professional dan Proton Workspace Premium buat bisnis. Menurut panduan dukungan Proton, Lumo Code tersedia di semua paket Lumo termasuk Free, dengan catatan lo memakai key sendiri.

Tarif resmi Lumo API yang diumumkan Proton, dalam dolar AS per satu juta token, seperti di bawah ini.

| Model | Input | Cached input | Output |
| --- | --- | --- | --- |
| Lumo Lite | $0.25 | $0.03 | $1 |
| Lumo Max | $1.50 | $0.30 | $5 |

Bersamaan dengan peluncuran ini, Proton memperkenalkan tiga paket konsumen baru. Basic mulai 9,99 dolar AS per bulan, Plus mulai 19,99 dolar AS per bulan, dan Ultra mulai 39,99 dolar AS per bulan. Paket Ultra sudah termasuk kredit API 50 dolar AS per bulan. Pelanggan Visionary mendapat semua fitur Ultra, tapi dengan kredit API 5 dolar AS per bulan. Paket Free tetap 0 dolar AS. Kredit yang termasuk dipakai lebih dulu dan kedaluwarsa di akhir tiap siklus bulanan, sementara kredit yang dibeli berlaku 12 bulan dan bisa dibeli mulai 20 dolar AS.

Angka di tabel dan paket ini diambil dari halaman peluncuran resmi Proton yang dibaca pada 11 Desember 2026. Beberapa ringkasan pihak ketiga sempat menulis angka berbeda, tapi yang dipakai di artikel ini adalah angka resmi Proton.

## Satu Catatan Buat yang Mau Build dari Source

Lumo Code memang open source dengan lisensi GPLv3, dan repositorinya sudah ada di GitHub di bawah organisasi ProtonLumo sejak 10 Desember 2026. Tapi kalau lo berniat mengompilasinya sendiri dari source, tahan dulu. README repositorinya sendiri menyatakan saat ini belum bisa membangun Lumo Code dari repositori tersebut, karena ia bergantung pada crate dari registry Rust internal Proton yang tidak bisa dijangkau dari luar. Proton berencana merilisnya segera, dan sampai saat itu cara yang disarankan adalah memasang lewat installer rilis yang tersedia.

Catatan ini penting karena label open source sering dibaca sebagai jaminan bahwa siapa pun bisa membangun dan mengaudit sendiri kapan saja. Buat Lumo Code hari ini, label itu benar soal lisensi dan keterbukaan kodenya, tapi kemampuan build dari luar masih tertunda. Itu bukan alasan buat mengabaikan alat ini, tapi alasan buat tidak melebih-lebihkan klaimnya.

## Cara Nyobain Hari Ini

Kalau lo penasaran, jalurnya sudah terbuka. Buka repositori ProtonLumo/lumo-code di GitHub, unduh installer sesuai sistem operasi lo, lalu buka folder proyek dan jalankan perintah `lumo`. Siapkan dulu API key yang mau lo pakai, entah key Lumo dari paket Ultra, key dari provider lain yang didukung, atau model lokal lewat Ollama kalau lo mau kode lo tidak keluar dari mesin sama sekali.

Mulai dari proyek kecil dulu, aktifkan privacy mode, dan jalankan `lumo verify` setelah sesi pertama lo selesai. Dengan begitu lo bisa merasakan sendiri seberapa jauh agen ini membantu, sekaligus melihat jejak apa yang ia tinggalkan. Lumo Code masih berumur satu hari saat artikel ini ditulis, jadi yang paling menentukan bukan janji peluncurannya, tapi bagaimana ia bertahan dipakai minggu demi minggu.

## Sumber

- [Proton, Lumo Code and API, 10 Desember 2026](https://proton.me/blog/lumo-code-api)
- [GitHub, ProtonLumo/lumo-code](https://github.com/ProtonLumo/lumo-code)
- [NeoTeo, Proton launches Lumo Code, but building it from the public repo is not yet possible, 11 Desember 2026](https://www.neoteo.com/en/proton-launches-lumo-code-but-building-it-from-the-public-repo-is-not-yet-possible)
- [ComputingForGeeks, Install Proton Lumo Code on Linux, 11 Desember 2026](https://computingforgeeks.com/install-lumo-code-linux/)

---
title: "GitHub Copilot Punya Model Keputusan, 32 Pertanyaan Sekali Jalan"
seoTitle: "GitHub Copilot Punya Model Keputusan, 32 Pertanyaan Sekali Jalan"
seoDescription: "GitHub Copilot kini punya decision models di public preview. Lo bisa tanya sampai 32 pertanyaan terstruktur sekali jalan lewat SDK atau CLI, tanpa ngobrol."
description: "GitHub Copilot kini punya decision models di public preview. Lo bisa tanya sampai 32 pertanyaan terstruktur sekali jalan lewat SDK atau CLI, tanpa ngobrol."
category: berita
tags: ["GitHub Copilot", "Decision Models", "AI Coding", "Automasi", "SDK"]
author: xdirga
publishedAt: 2026-12-13T17:10:00+07:00
status: published
featured: false
trending: false
cover: /covers/github-copilot-decision-models-32-pertanyaan.jpg
coverAlt: "Ilustrasi panel abstrak teal gelap dengan jalur percabangan magenta dan cyan menuju kartu pilihan tanpa teks, tanpa karakter"
---

Script triase lo cuma butuh jawaban pendek. Issue ini perlu eskalasi atau tidak. Labelnya bug atau fitur. Output agen ini lolos atau perlu diulang. Selama ini pertanyaan sekecil itu sering lo titipkan ke model chat besar, lalu kode lo sibuk memotong kalimat jawabannya supaya bisa dibaca mesin.

GitHub memotong jalan memutar itu pada 12 Desember 2026. Lewat changelog resminya, GitHub mengumumkan decision models sekarang bisa dipakai secara programatik dalam public preview di Copilot SDK dan semua klien Copilot. Model ini tidak diajak ngobrol. Lo kasih pertanyaan terstruktur, dia mengembalikan probabilitas buat tiap jawaban yang lo izinkan.

## Bukan Model Baru di Picker Editor Lo

Hal pertama yang perlu lo pegang justru batasnya. Decision models tersedia dalam public preview di semua paket GitHub Copilot, tapi hanya buat pemakaian programatik dan headless. Modelnya tidak muncul di interactive model picker, jadi jangan lo cari di daftar model tempat lo biasa memilih model chat di editor.

Posisinya memang beda. Model chat menulis penjelasan. Decision model memilih di antara jawaban yang sudah lo tentukan. GitHub menyebut contoh pemakaiannya buat agen dan alur automasi yang butuh klasifikasi atau routing cepat, misalnya memeriksa apakah sebuah issue perlu eskalasi, memilih tool atau workflow, dan memberi skor ke sebuah output, semuanya tanpa menghabiskan satu giliran chat penuh.

Tiga bentuk pertanyaannya juga sudah dikunci dari awal. Ada pertanyaan ya atau tidak, ada pilihan ganda, dan ada pertanyaan skor. Jawabannya datang sebagai probabilitas buat tiap pilihan dalam satu kali jalan, bukan sebagai paragraf yang harus lo parse lagi.

## Dua Pintu Masuk, SDK dan Baris Perintah

Pintu pertama lewat Copilot SDK. Lo memakai RPC bernama `decisions.ask` buat mengajukan sampai 32 pertanyaan terstruktur di atas satu konteks bersama dalam satu request. Buat tahu model keputusan apa saja yang tersedia di akun lo, ada `models.list`, dan GitHub menyebut dua nama di antaranya yaitu `gpt-6-luna-decisions` dan `microsoft-decision-1-1`.

Pintu kedua lewat baris perintah. Di klien atau workflow Copilot mana pun, lo bisa memanggilnya secara headless lewat `copilot -p` dengan opsi `--decision` buat pertanyaan boolean atau pilihan ganda. Konteks bersamanya masuk lewat standard input yang lo pipe, lalu keluarannya berupa teks ringkas atau JSONL yang enak dibaca script, skill, dan workflow.

| Jalur | Yang lo panggil | Bentuk pertanyaan | Keluarannya |
| --- | --- | --- | --- |
| Copilot SDK | `decisions.ask` dan `models.list` | Ya atau tidak, pilihan ganda, skor | Probabilitas tiap jawaban |
| Baris perintah | `copilot -p` dengan `--decision` | Boolean dan pilihan ganda | Teks ringkas atau JSONL |

Tabel itu gue susun dari changelog resmi GitHub. Perhatikan beda kecilnya, pertanyaan skor disebut di jalur SDK, sedangkan opsi baris perintah disebut buat boolean dan pilihan ganda. Kalau workflow lo butuh skor, jalur SDK yang disebut GitHub lebih lengkap.

## Contoh Alur Triase yang Bisa Lo Bayangkan

Bayangkan satu issue masuk ke repo lo tengah malam. Konteksnya satu, tapi pertanyaan lo banyak. Perlu eskalasi atau tidak. Ini duplikat atau bukan. Menyentuh pembayaran atau tidak. Aman diberi label otomatis atau harus manusia yang melihat. Kualitas laporannya cukup atau kurang.

Dengan pola lama, tiap pertanyaan bisa berarti satu panggilan chat dan satu sesi parsing. Dengan decision models, 32 pertanyaan itu bisa lo ajukan sekaligus di atas konteks issue yang sama. Kode lo tinggal membaca probabilitasnya lalu bercabang. Yang probabilitasnya tinggi dan risikonya rendah jalan otomatis. Yang ragu ragu masuk antrean manusia.

Di sinilah elemen yang paling menarik buat gue. Angka probabilitasnya jangan lo perlakukan sebagai vonis. Perlakukan sebagai sinyal routing. Contoh ambang buatan gue sendiri begini, probabilitas eskalasi di atas 0,85 langsung naik ke manusia, di bawah 0,40 masuk antrean biasa, dan di tengah tengahnya lo minta model chat atau manusia memberi alasan. Ambang itu bukan dari GitHub, itu contoh desain yang wajib lo kalibrasi pakai data lo sendiri.

Kalau lo belum pernah membandingkan Copilot dengan alat coding lain, pijakan lamanya ada di [AI coding gratis buat pemula](/artikel/ai-coding-gratis-copilot-cursor-codex/). Dan kalau lo penasaran kenapa model yang menjawab pakai angka lagi ramai, kemarin blog ini membahas [Perplexity Decider yang masuk NVIDIA NIM](/artikel/perplexity-decider-masuk-nvidia-nim-endpoint-gratis/), produk berbeda dengan gagasan yang berdekatan.

## Yang Belum GitHub Umumkan

Pengumuman GitHub ini pendek, dan yang tidak disebut sama pentingnya dengan yang disebut. Laporan pendukung dari DEV Community pada 13 Desember 2026 mencatat GitHub belum menerbitkan angka latensi, harga per request atau per pertanyaan, batas rate, batas ukuran konteks di luar batas 32 pertanyaan, dan perilaku cache. Jadi belum ada yang bisa jujur mengutip biaya triase per issue hanya dari pengumuman ini.

Statusnya juga masih public preview. Nama model, bentuk RPC, dan flag baris perintah bisa berubah sebelum rilis umum, dan GitHub belum mengumumkan tanggal rilis umumnya. Buat lo yang mau mencobanya di workflow beneran, bungkus panggilan `decisions.ask` di balik antarmuka tipis buatan lo sendiri. Kalau bentuknya berubah nanti, yang lo ubah satu tempat, bukan semua script yang berserakan.

Satu peringatan lagi soal probabilitasnya. Probabilitas boolean itu perkiraan model bahwa jawabannya benar, bukan skor kepercayaan yang terkalibrasi. Angka 0,80 tidak menjamin jawaban itu benar delapan puluh persen di data lo. Catat pertanyaannya, probabilitasnya, dan hasil akhirnya, lalu tentukan ambang dari catatan itu per pertanyaan.

## Uji Kecil Sebelum Lo Pasang di Jalur Penting

Pilih satu langkah routing yang sekarang paling sering lo titipkan ke model chat. Tulis pertanyaannya dalam bentuk tertutup, jalankan decision model di samping sistem lama lo tanpa mengubah keputusan apa pun, lalu bandingkan hasilnya selama beberapa hari. Kalau probabilitasnya sejalan dengan keputusan akhir manusia, baru lo naikkan jadi otomatis buat kasus yang risikonya rendah.

Jangan mulai dari keputusan yang tidak bisa dibatalkan. Mulai dari label, antrean, dan skor. Di situlah model keputusan ini memang dirancang bekerja, cepat, terstruktur, dan tanpa basa basi chat. Sisanya, biar data lo sendiri yang membuktikan apakah 32 pertanyaan sekali jalan itu benar benar menghemat waktu di pipeline lo.

## Sumber

- [Decision models in GitHub Copilot, GitHub Changelog](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/)
- [GitHub Copilot Decision Models, DEV Community](https://dev.to/paullovelace/github-copilot-decision-models-32-structured-answers-in-one-pass-no-chat-turn-46fb)

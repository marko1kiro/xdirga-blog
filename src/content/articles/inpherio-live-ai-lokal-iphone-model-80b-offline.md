---
title: "Inpherio Live Rilis, AI 80B Jalan Offline di iPhone"
seoTitle: "Inpherio Live Rilis, AI 80B Jalan Offline di iPhone"
seoDescription: "Inpherio Live rilis 31 Desember 2026 gratis di App Store buat iPhone, iPad, dan Mac. Model 80B diklaim jalan offline, ini cara kerja dan batasnya."
description: "Inpherio Live rilis 31 Desember 2026 gratis di App Store buat iPhone, iPad, dan Mac. Model 80B diklaim jalan offline, ini cara kerja dan batasnya."
category: berita
tags: ["inpherio live", "ai lokal iphone", "model ai offline", "qwen3 next 80b", "app store", "ai tanpa internet"]
author: xdirga
publishedAt: 2027-01-01T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/inpherio-live-ai-lokal-iphone-model-80b-offline.jpg
coverAlt: "Ponsel dan tablet tanpa teks di atas meja teal gelap dengan aliran cahaya magenta dan cyan yang berputar di dalam perangkat tanpa karakter"
---

Model 45 GB jalan di ponsel bermemori 12 GB. Kalimat itu kedengaran seperti trik pemasaran sampai lo baca cara kerjanya, dan ternyata triknya memang ada, hanya saja triknya masuk akal. Inpherio Live dirilis gratis di App Store pada 31 Desember 2026 buat iPhone, iPad, dan Mac dalam satu listing yang sama.

Aplikasi ini menjalankan model bahasa, model vision, dan model suara langsung di perangkat lo. Tidak ada akun, tidak ada cloud, dan sesudah model selesai diunduh internet tidak dibutuhkan lagi. Buat lo yang selama ini mengira AI lokal itu urusan laptop, rilis ini menggeser panggungnya ke saku celana.

## Gratisnya Dapat Apa Saja

Versi gratisnya sudah mencakup chat, vision, embeddings, Whisper buat mengubah rekaman jadi teks, dan Kokoro buat membacakan jawaban dengan suara. Model bahasanya membentang dari 0,5 miliar parameter sampai 120 miliar parameter menurut katalog pembuatnya, sementara model visionnya bisa membaca foto, tangkapan layar, dan struk.

Lo juga bisa membawa model sendiri dalam format GGUF dari Hugging Face, AirDrop, USB, atau browser. Aplikasi akan memberi tahu sebelum unduhan dimulai apakah model pilihan lo sanggup jalan di perangkat lo, jadi lo tidak membuang waktu mengunduh berkas raksasa yang ujungnya gagal dimuat. Kebiasaan memberi peringatan di muka ini terasa sepele, padahal justru di situlah banyak aplikasi AI lokal lain bikin orang kapok di percobaan pertama.

Kalau lo mau membandingkan rasa AI lokal di laptop, artikel soal [Ollama buat menjalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) masih jadi titik mulai yang enak. Bedanya, Inpherio Live mengemas semuanya jadi aplikasi App Store biasa tanpa terminal.

## Kenapa Model Raksasa Bisa Muat

Penghalang AI di ponsel selama ini adalah memori. iPhone 17 Pro Max punya memori 12 GB, dan iOS hanya mengizinkan satu aplikasi memakai sekitar separuhnya. Itu sebabnya kebanyakan aplikasi AI ponsel berhenti di model 3 atau 4 miliar parameter.

Jalan keluarnya bernama mixture of experts. Model jenis ini menyimpan banyak ahli kecil dan hanya memakai beberapa ahli untuk tiap kata. Qwen3 Next 80B misalnya punya 80 miliar parameter, tetapi yang aktif pada satu waktu hanya sekitar 3 miliar. Fitur berbayar bernama Plus memanfaatkan sifat itu dengan menyimpan bagian bersama di memori dan membaca ahli yang dibutuhkan tiap kata langsung dari penyimpanan flash saat jawaban sedang ditulis. Sistem operasi ikut menyimpan ahli yang sering muncul, jadi kecepatannya tidak ambruk seperti membaca seluruh berkas berulang kali.

Plus dijual sekali bayar seharga 7,99 poundsterling di Inggris, bukan langganan, dan satu pembelian berlaku buat iPhone, iPad, dan Mac dengan akun Apple yang sama. Harga di App Store Indonesia tidak disebut di pengumuman resminya, jadi cek angka lokalnya langsung di halaman aplikasi sebelum lo memutuskan. Pembuatnya menyebut Plus sebagai satu satunya fitur berbayar, sisanya gratis.

## Cepatnya Segitu, Bacanya Seenak Apa

Angka kecepatan di bawah ini hasil benchmark aplikasi mereka sendiri, jadi perlakukan sebagai klaim pembuat yang belum direproduksi pihak luar. Supaya angkanya lebih kebayang, gue ubah token per detik menjadi perkiraan kata per menit memakai patokan dari pengumuman yang sama, satu token kira kira tiga per empat kata.

| Model dan mode | Token per detik di iPhone 17 Pro Max | Perkiraan kata per menit hitungan gue |
| --- | --- | --- |
| Llama 3.2 3B mode gratis | 29,3 | Sekitar 1.319 kata |
| Qwen3 Coder 30B mode Plus | 13,4 | Sekitar 603 kata |
| Qwen3 Next 80B mode Plus | 5,6 | Sekitar 252 kata |
| Model 120B mode Plus | 1,6 | Sekitar 72 kata |

Pembuatnya bilang kecepatan di atas sekitar 5 token per detik sudah mengimbangi kecepatan baca yang nyaman. Artinya model 80B di iPhone masih masuk wilayah bisa dibaca sambil jalan, sedangkan model 120B di ponsel lebih cocok disebut bahan penasaran daripada alat kerja. Di iPad Pro bermemori 16 GB model 80B yang sama diklaim mencapai 11,1 token per detik, jadi tablet jelas panggung yang lebih lega buat kelas ini.

Buat urusan suara, Whisper di dalam aplikasi ini sejalan dengan bahasan lama soal [transkripsi rekaman jadi teks gratis pakai Whisper](/artikel/transkripsi-rekaman-jadi-teks-gratis-pakai-whisper/). Bedanya sekarang prosesnya pindah ke ponsel dan tidak butuh koneksi sesudah modelnya turun.

## Ponsel Lo Jadi Server Buat Laptop

Bagian yang paling gue suka justru bukan chatnya. Inpherio Live bisa menyalakan server lokal, lalu aplikasi lain di jaringan WiFi yang sama bisa memakai model di ponsel lo lewat API bergaya OpenAI atau Ollama. Setiap permintaan wajib membawa kunci yang lo pegang sendiri, jadi tetangga satu jaringan tidak bisa ikut menumpang begitu saja.

Rute yang disediakan adalah rute standar yang sudah dikenal banyak alat. Contoh panggilannya kira kira begini, dengan alamat dan kunci contoh yang wajib lo ganti dari tampilan aplikasi lo sendiri.

```bash
curl http://alamat-ponsel-lo:port/v1/chat/completions \
  -H "Authorization: Bearer kunci-dari-aplikasi" \
  -H "Content-Type: application/json" \
  -d '{"model":"nama-model","messages":[{"role":"user","content":"Halo"}]}'
```

Skenarionya nyata buat laptop bermemori kecil, asisten pribadi rumahan, atau sekadar menguji model sebelum lo memutuskan menjalankannya di tempat lain. Kode yang lo tulis menghadap ponsel ini juga tidak perlu dirombak kalau nanti pindah ke API berbayar, karena bentuk rutenya sama. Buat gambaran model terbuka lain yang baru dibuka minggu ini, baca juga [River-1-Base yang dibuka sebagai model open weight 2,66 triliun parameter](/artikel/river-1-base-model-open-weight-2-66t-empat-orang/), kontrasnya lucu karena yang satu butuh unduhan 5,32 TB dan yang ini muat di saku.

## Syarat dan Batas yang Perlu Lo Tahu

Aplikasi ini jalan di iPhone dan iPad dengan iOS 17 atau lebih baru, serta Mac berchip Apple silicon dengan macOS 14 atau lebih baru. Versi App Store sifatnya berdiri sendiri dan tidak tersambung ke marketplace Inpherio, jadi jangan berharap ponsel lo menghasilkan uang dari aplikasi ini. Jalur menghasilkan uang itu ada di unduhan terpisah khusus Mac bernama Inpherio Live Market, bukan di aplikasi yang dibahas di sini.

Batas lainnya tetap soal ruang simpan. Model 45 GB tetap memakan 45 GB ruang di ponsel lo meskipun memorinya diakali, jadi cek sisa penyimpanan sebelum semangat mengunduh kelas terbesar. Mulai dari model kecil dulu, jalankan benchmark bawaannya di perangkat lo sendiri, baru naik kelas kalau angkanya masuk akal buat kebutuhan lo.

Sumber bacaan lo bisa mulai dari [pengumuman resmi Inpherio Live di App Store](https://inpherio.co.uk/blog/local-ai-app-iphone-ipad-mac-app-store).

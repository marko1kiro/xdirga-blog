---
title: "Ling-3.3-flash Open Weight 560B, Lisensi MIT"
seoTitle: "Ling-3.3-flash Open Weight 560B, Lisensi MIT"
seoDescription: "inclusionAI merilis Ling-3.3-flash open weight 560B aktif 25B pada 25 Desember 2026. Lisensinya MIT, konteksnya 1 juta token, bobotnya sekitar 567 GB."
description: "inclusionAI merilis Ling-3.3-flash open weight 560B aktif 25B pada 25 Desember 2026. Lisensinya MIT, konteksnya 1 juta token, bobotnya sekitar 567 GB."
category: berita
tags: ["ling-3.3-flash", "inclusionai", "model open weight", "ai gratis", "lisensi mit"]
author: xdirga
publishedAt: 2026-12-26T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/ling-3-3-flash-open-weight-560b-lisensi-mit.jpg
coverAlt: "Hamparan kubus kaca gelap teal sejauh mata memandang dengan sekelompok kecil kubus magenta dan cyan menyala dan seberkas cahaya cyan menuju layar kosong di kejauhan, tanpa teks dan tanpa karakter"
---

Bayangin lo dikasih kunci gudang raksasa secara gratis, isinya lengkap, lo boleh pakai buat jualan, tapi gudangnya sendiri sebesar lapangan dan cuma muat di tanah orang kaya. Kurang lebih begitu rasa rilis Ling-3.3-flash dari inclusionAI, tim AI milik Ant Group, yang bobotnya diterbitkan terbuka di Hugging Face pada 25 Desember 2026.

Model ini campuran ahli multimodal asli, artinya sejak awal dia dirancang membaca teks, gambar, dan video dalam satu jendela konteks 1 juta token. Ukuran totalnya 560 miliar parameter, yang aktif tiap token cuma 25 miliar. Buat lo yang dulu sempat nyobain [Ling 3.2 Flash gratis di OpenRouter](/artikel/ling-3-2-flash-gratis-openrouter/), ini generasi berikutnya di kelas ukuran yang sama, tapi cara aksesnya beda total karena yang dibagikan kali ini bobot mentahnya.

## Lisensinya yang Bikin Rilis Ini Beda

Bagian paling bersih dari rilis ini justru bukan angkanya, melainkan lisensinya. Repositori resminya ditandai lisensi MIT, lisensi longgar yang intinya membolehkan lo mengunduh, mengubah, sampai menjual produk turunan selama pemberitahuan hak ciptanya tetap lo sertakan. Tidak ada batas pendapatan, tidak ada ambang jumlah pengguna, tidak ada negosiasi komersial terpisah yang harus lo urus dulu.

Bandingkan rasanya dengan [Hy4.1 Flash open weight](/artikel/hy4-1-flash-open-weight-220b-aktif-12b/) yang terbit sehari sebelumnya dengan lisensi khusus Tencent, atau [GLM-5.4 open weight](/artikel/glm-5-4-open-weight-780-gb-loop-transformer/) yang juga baru lo baca minggu ini. Di tengah banjir model raksasa akhir Desember, Ling-3.3-flash menawarkan syarat pakai paling sederhana. Masalahnya, syarat sederhana tidak membuat perangkat kerasnya ikut sederhana.

## Hitungan Gue Soal 567 GB Itu

Metadata resmi Hugging Face mencatat 564.465.283.888 parameter tersimpan dengan total ukuran berkas 566.702.211.967 byte, jadi sekitar 567 GB yang harus lo unduh dan simpan. Angka aktif 25 miliar memang terdengar ringan, tapi itu cuma bagian yang bekerja per token. Sisanya tetap harus tinggal di memori karena ahli yang tidak terpilih hari ini bisa terpilih di token berikutnya.

Gue hitung sendiri berapa lama unduhannya di kecepatan internet yang realistis, tanpa overhead dan tanpa putus di tengah jalan.

| Kecepatan unduh | Perkiraan waktu unduh 567 GB |
| --- | --- |
| 20 Mbps | Sekitar 63 jam |
| 100 Mbps | Sekitar 12,6 jam |
| 1 Gbps | Sekitar 1,3 jam |

Rasio aktifnya juga gue hitung dari angka resmi mereka. Dua puluh lima dibagi 560 hasilnya sekitar 4,46 persen, jadi dari seluruh model yang lo simpan, yang benar benar menyala tiap token kurang dari seperduapuluh bagiannya. Efisien di komputasi, boros di tempat parkir. Dua hal itu memang pasangan tetap di model campuran ahli sebesar ini.

## Isi Mesinnya, Tanpa Bahasa Pemasaran

Tabel arsitektur resmi mereka mencatat 72 lapis transformer, tersusun dari 63 lapis KDA dan 9 lapis CSA dengan pola tujuh banding satu, ditambah 4 lapis padat. Ahli yang diarahkan ada 512, ahli bersamanya 1, dan yang aktif tiap token 8 ahli. Kosakatanya 157.184 token. Angka angka ini bukan hiasan, karena pola lapis itulah yang membuat konteks 1 juta token terasa masuk akal buat mereka tawarkan.

Resep resmi buat menjalankannya juga sudah diterbitkan sejak hari pertama lewat SGLang dan vLLM. Konteks penuh 1 juta token minta 8 GPU kelas 141 GB seperti H200 atau B200, atau 4 unit GB300. Catatan jujurnya, SGLang baru menandai konfigurasi 4 GB300 yang terverifikasi di satu host, sedangkan resep B300, B200, dan H200 masih berstatus belum terverifikasi di sisi mereka. Jadi resepnya ada, bukti lapangannya belum merata.

Satu hal lagi yang wajib lo tahu sebelum asal menjalankan perintah dari kartu modelnya. Prosesor multimodalnya butuh bendera trust remote code, artinya lo memberi izin menjalankan kode yang ikut terkirim di repositori itu. Buat server produksi, izin semacam itu harus lo baca dulu isinya, bukan lo tempel membabi buta.

```bash
docker pull lmsysorg/sglang:ling-3.3-flash
```

Perintah di atas cuma langkah mengambil citra resminya. Menjalankan servernya tetap urusan node multi GPU, bukan laptop yang lagi lo pakai baca artikel ini.

## Skornya Naik, Tapi Baca Catatan Kakinya

Di kartu model resminya, inclusionAI melaporkan skor 41 di Artificial Analysis Intelligence Index versi 5.1.1, naik 11 poin dari 30 milik generasi sebelumnya. Terminal Bench Science naik dari 19,1 persen ke 39,0 persen, AutomationBench AA dari 64,4 ke 78,7, dan tingkat halusinasi di AA Omniscience turun dari 34,7 persen ke 20,8 persen sementara akurasinya naik tipis dari 31,8 persen ke 34,0 persen.

Angka angka itu laporan mereka sendiri dan belum direplikasi pihak independen saat bobotnya turun. Kartu modelnya juga terus terang soal dua benchmark agen yang mereka ubah sebelum evaluasi. Sebanyak 32 dari 87 tugas SkillsBench mereka perbaiki rubrik dan instruksinya, dan 28 dari 108 tugas Toolathlon mereka benahi lingkungan serta jawaban acuannya. Alasannya bisa masuk akal, tapi artinya skor dari dua benchmark itu tidak lagi persis memakai soal versi aslinya. Lo berhak tahu itu sebelum ikut mengutip angkanya ke mana mana.

Mode berpikirnya menyala secara bawaan dan bisa lo matikan per permintaan lewat pengaturan templat obrolan. Buat beban kerja yang butuh jawaban cepat dan murah, saklar itu penting. Buat soal rumit, biarkan dia berpikir lebih lama.

## Jadi Buat Lo, Ini Kabar Apa

Buat pengguna gratisan seperti kebanyakan pembaca blog ini, Ling-3.3-flash hari ini bukan mainan yang bisa langsung lo coba dari browser. Tidak ada jalur API gratis resmi yang diumumkan bersama rilis ini, dan bobotnya menuntut server multi GPU. Nilai rilisnya ada di tempat lain. Lisensi MIT di model sekelas ini menekan harga dan syarat layanan turunan yang bakal dibangun orang lain di atasnya, dan tekanan itu biasanya sampai ke pengguna akhir dalam bentuk pilihan yang lebih murah.

Jadi simpan dulu namanya di daftar pantauan lo. Kalau nanti ada penyedia yang menawarkannya lewat API, lo sudah tahu persis apa yang lo beli, berapa besar mesin di belakangnya, dan kenapa lisensinya membuat penawaran itu mungkin ada. Gudangnya memang belum muat di halaman lo, tapi kuncinya sekarang dipegang semua orang.

## Sumber

- [Kartu model resmi Ling-3.3-flash di Hugging Face](https://huggingface.co/inclusionAI/Ling-3.3-flash)
- [Liputan TSN soal rilis open weight Ling-3.3-flash](https://tsnmedia.org/inclusionai-ling-3-3-flash-open-weights/)

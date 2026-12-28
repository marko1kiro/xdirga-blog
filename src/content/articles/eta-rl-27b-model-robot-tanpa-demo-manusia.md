---
title: "ETA-RL-27B, Model Robot 27B Tanpa Demo Manusia"
seoTitle: "ETA-RL-27B, Model Robot 27B Tanpa Demo Manusia"
seoDescription: "OpenMOSS merilis ETA-RL-27B, model robot open weight 27B yang belajar dari simulasi tanpa demo manusia. Bobotnya Apache 2.0, ini angka dan batasnya."
description: "OpenMOSS merilis ETA-RL-27B, model robot open weight 27B yang belajar dari simulasi tanpa demo manusia. Bobotnya Apache 2.0, ini angka dan batasnya."
category: berita
tags: ["eta-rl-27b", "openmoss", "model robot", "open weight", "apache 2.0"]
author: xdirga
publishedAt: 2026-12-28T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/eta-rl-27b-model-robot-tanpa-demo-manusia.jpg
coverAlt: "Ilustrasi abstrak grid simulasi teal gelap dengan blok geometris melayang dan aliran cahaya magenta cyan, tanpa teks dan tanpa karakter"
---

Bayangkan lo ngajarin robot menyusun piring tanpa pernah sekalipun memperagakan caranya. Tidak ada rekaman tangan manusia yang ditiru, tidak ada contoh gerakan yang dihafal. Yang ada cuma dunia simulasi yang memberi nilai tiap kali tugasnya berhasil atau gagal, lalu modelnya belajar dari nilai itu berulang ulang.

Itulah taruhan OpenMOSS lewat ETA-RL-27B yang model cardnya muncul di Hugging Face pada 26 Desember 2026. Model ini agen embodied multimodal berukuran 27B yang dilatih dengan reinforcement learning berreward terverifikasi dari ujung ke ujung. Liputan TSN merangkum klaim timnya dengan lugas, pelatihannya murni dari simulasi dan nol demonstrasi manusia. Bobotnya bisa lo unduh terbuka, jadi klaim sebesar itu sekarang bisa diperiksa orang lain, bukan cuma dibaca di pengumuman.

## Belajar Dari Nilai, Bukan Dari Contoh

Cara lazim melatih robot adalah mengumpulkan demonstrasi manusia sebanyak banyaknya, lalu model meniru gerakan itu. Jalur ini mahal karena tiap tugas baru butuh contoh baru dari orang yang benar benar menggerakkan robotnya. OpenMOSS membalik urutannya. Simulator yang menentukan apakah sebuah tugas selesai, dan sinyal berhasil atau gagal itulah yang jadi guru modelnya.

Menurut OpenMOSS, model ini dilatih pada 186 tugas simulasi. Titik awalnya bukan model kosong, melainkan Qwen3.8-27B yang kemudian dilatih lanjut sampai checkpoint bernama RL Step 436. Detail itu penting buat membaca angkanya nanti. Kemampuan bahasa dan penglihatan umumnya datang dari model dasar, sedangkan keterampilan mengendalikan robotnya yang diasah lewat latihan simulasi tadi.

Masukan yang diterima model juga bukan cuma teks. Dia membaca pengamatan RGB dan RGB-D dari banyak sudut kamera plus propriosepsi mentah robot, yaitu data soal posisi dan keadaan sendi robot itu sendiri. Jadi modelnya melihat meja dari beberapa arah sambil tahu tangannya sedang berada di mana. Kombinasi itu yang dia pakai buat merencanakan tugas manipulasi yang langkahnya panjang.

## Skor Simulasinya Tinggi, Catatannya Jelas

Di Full-Bench yang berisi 438 tugas simulasi dari 6 benchmark, OpenMOSS melaporkan keberhasilan 1.736 dari 2.190 episode atau 79,27 persen. Rinciannya tidak rata. LIBERO-Std mencatat 86,92 persen dan LIBERO-Pro2 mencatat 86,00 persen, sementara RoboCasa yang berisi tugas dapur hanya 60,85 persen dan RoboTwin 2.0 dengan tugas dua lengan berada di 66,00 persen. Buat gue sebaran itu justru bikin laporannya terasa lebih jujur daripada satu angka besar tanpa rincian.

Ujian yang lebih menarik adalah VLABench lima trek resmi yang disebut 100 persen di luar distribusi latihan. Di sana model dasarnya hanya berhasil 59 dari 247 episode atau 23,89 persen, sedangkan ETA-RL-27B mencapai 190 dari 250 episode atau 76,00 persen. Lonjakan di tugas yang belum pernah dilihat itu inti klaim generalisasinya. Kalau angka ini bertahan saat diuji pihak lain, artinya keterampilan yang dipelajari di simulasi memang berpindah ke tugas baru.

Ada satu hasil kecil yang menurut gue wajib lo baca sebelum terkesan. Saat kriteria verifier di ruang kerja dicabut, skornya malah naik tipis ke 79,73 persen. Tapi saat promptnya dikembalikan ke prompt mentah benchmark tanpa kriteria, skornya jatuh ke 68,24 persen. Selisih sebelas poin lebih itu menunjukkan cara tugas dirumuskan ikut menentukan hasil. Modelnya pintar, tapi rumusan perintah yang dia terima juga memegang peran besar.

Semua angka di atas adalah laporan OpenMOSS sendiri dan belum ada yang mereproduksinya secara independen. Model cardnya sendiri mengingatkan hasil simulasi ini tidak menjamin performa yang setara di robot fisik atau pada ekspor terkuantisasi. Jadi posisi yang sehat buat lo adalah menganggapnya klaim kuat yang menunggu pembuktian, mirip cara lo membaca rilis model robot terbuka seperti [Spirit v1.8](/artikel/spirit-v18-model-robot-open-source/) yang pernah gue bahas.

## Robotnya Dikendalikan Lewat Antarmuka Agent Coding

Bagian paling unik dari rilis ini menurut gue bukan ukurannya, melainkan pintu masuknya. ETA-RL-27B berinteraksi dengan lingkungan simulasi dan robot sungguhan lewat antarmuka kontrol bernama Clean MCP, ditambah folder robot_sdk yang sifatnya opsional. Dia jalan di dalam lima harness coding open source yang sudah akrab buat developer, yaitu pi, codex, kimi_code, opencode, dan deepseek_harness.

Empat operasi Clean MCP itu gue susun jadi tabel alur biar kebayang urutan kerjanya.

| Operasi | Peran dalam alur |
| --- | --- |
| `observe` | Mengambil pengamatan kamera dan keadaan robot |
| `set_controller` | Menyiapkan pengendali yang akan menjalankan gerakan |
| `execute` | Menjalankan aksi yang dipilih model |
| `submit` | Menyerahkan hasil tugas buat dinilai |

Pola ini menyambungkan dunia robot ke perkakas yang biasa lo pakai buat [menjalankan model AI di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/), hanya saja keluaran akhirnya bukan teks melainkan gerakan. Antarmuka yang sama juga yang dipakai saat evaluasinya dijalankan, jadi angka benchmark tadi lahir dari jalur kontrol yang sama dengan yang akan lo pakai. Itu detail yang sering hilang di rilis lain.

## Unduh Terbuka, Tapi Mesin Lo Harus Kuat

Bobot yang dirilis adalah checkpoint BF16 penuh yang belum terkuantisasi, terpecah jadi 8 shard Safetensors dengan total sekitar 54,71 GB. Model cardnya berlisensi Apache 2.0 dan unduhannya tidak digembok. Perintah resmi buat mengambilnya sederhana saja.

```bash
hf download OpenMOSS-Team/ETA-RL-27B --local-dir ./ETA-RL-27B
```

Delapan shard itu harus tetap bersama file pendampingnya seperti konfigurasi model, konfigurasi generasi, konfigurasi prosesor, dan template chat bawaannya. Arsitekturnya memakai 48 lapis atensi linear GDN ditambah 16 lapis atensi penuh, dengan konteks maksimum 262.144 token. Ada juga model draft pendamping bernama ETA-RL-27B-DSpine buat mempercepat decoding secara spekulatif tanpa mengubah keluaran.

Ukuran 54,71 GB itu artinya rilis terbuka ini bukan mainan laptop biasa. Lo butuh perangkat keras yang sanggup menampung bobot sebesar itu sebelum bicara kecepatan. Di sinilah bedanya bobot terbuka dan gratis dipakai, lisensinya longgar tapi ongkos menjalankannya tetap lo yang tanggung. Pembaca yang mengikuti [Hugging Face Spaces](/artikel/hugging-face-spaces-coba-ribuan-model-ai-gratis/) akan kenal pola ini, aksesnya terbuka namun sumber dayanya tetap jadi pagar.

Satu catatan lisensi lagi yang jangan lo lewatkan. Model card di Hugging Face menulis Apache 2.0, tetapi catatan lisensi repo kode OpenETA-RL di GitHub terbaca NOASSERTION oleh API GitHub, artinya GitHub tidak mengenali lisensi baku di sana. Kalau lo berencana memakai kodenya juga, baca file lisensi di repo itu sendiri sebelum membangun apa pun di atasnya. Bobot dan kode adalah dua hal yang lisensinya bisa berbeda.

## Yang Perlu Lo Tunggu Sebelum Ikut Berani

OpenMOSS sendiri menulis tugas manipulasi horizon panjang yang kaya kontak dan butuh toleransi ketat masih menantang buat model ini. Anjuran resminya juga tegas. Validasi dulu aksinya di simulasi sebelum dipasang ke robot fisik, jaga pagar keamanan perangkat keras yang mandiri, dan tetap awasi robot sungguhan dengan manusia. Anjuran itu bukan basa basi, karena model yang salah menilai posisi bisa menggerakkan lengan besi ke arah yang tidak lo inginkan.

Langkah paling masuk akal buat lo sekarang adalah menandai rilis ini lalu menunggu dua hal. Pertama, reproduksi independen atas skor Full-Bench dan VLABench tadi. Kedua, kejelasan lisensi repo kodenya. Sambil menunggu, unduhan resminya sudah tersedia buat yang punya mesin cukup kuat dan rasa penasaran yang cukup besar. Robot yang belajar tanpa contoh manusia itu gagasan yang layak diuji, dan sekarang bahan ujinya terbuka buat siapa pun yang sanggup menjalankannya.

## Sumber

- [Model card resmi ETA-RL-27B di Hugging Face](https://huggingface.co/OpenMOSS-Team/ETA-RL-27B)
- [Liputan TSN soal rilis ETA-RL-27B](https://tsnmedia.org/openmoss-eta-rl-27b-robot-agent/)

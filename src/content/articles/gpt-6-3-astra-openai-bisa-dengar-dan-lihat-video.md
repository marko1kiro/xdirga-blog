---
title: "GPT-6.3 Astra, Model OpenAI yang Bisa Dengar dan Lihat"
seoTitle: "GPT-6.3 Astra, Model OpenAI yang Bisa Dengar dan Lihat"
seoDescription: "GPT-6.3 Astra rilis 11 Desember 2026 dengan persepsi audio dan video langsung plus persistent mode lebih dari sehari. Ini harga API dan siapa yang kebagian."
description: "GPT-6.3 Astra rilis 11 Desember 2026 dengan persepsi audio dan video langsung plus persistent mode lebih dari sehari. Ini harga API dan siapa yang kebagian."
category: berita
tags: ["GPT-6.3 Astra", "OpenAI", "ChatGPT", "Codex", "model AI", "persistent mode"]
author: xdirga
publishedAt: 2026-12-12T12:50:00+07:00
status: published
featured: false
trending: false
cover: /covers/gpt-6-3-astra-openai-bisa-dengar-dan-lihat-video.jpg
coverAlt: "Ilustrasi gelombang suara dan bingkai video abstrak magenta cyan melayang di atas meja teal gelap, tanpa teks dan tanpa karakter"
---

Bunyi raket kena bola, bunyi bola mantul, lalu bunyi sepatu geser di lapangan. Dari tiga bunyi itu plus gerakan pemainnya, GPT-6.3 Astra merekonstruksi jalur bola tenis dalam tiga dimensi, lengkap dengan pandangan seberapa tinggi bola melewati net dan peta pantulannya dari atas. Demo itu yang dipakai OpenAI buat nunjukin beda model barunya, dan jujur saja demo itu lebih gampang dipahami daripada tabel benchmark mana pun.

OpenAI memperkenalkan GPT-6.3 Astra pada 11 Desember 2026 sebagai model flagship barunya. Pendahulunya baru dibahas di blog ini lewat [GPT-6.2 Astra dan Sol](/artikel/gpt-6-2-astra-sol-openai/), jadi jarak antar generasi Astra memang makin rapat. Yang berubah kali ini ada dua hal besar. Astra untuk pertama kalinya bisa mempersepsi gerakan dan suara secara langsung, dan ada mode kerja baru yang membiarkan model ini menggarap satu permintaan berjam jam, kadang lebih dari sehari.

## Dengar Bunyinya, Bukan Cuma Baca Transkripnya

Selama ini model OpenAI menganalisis rekaman lewat alat bantu. Suara diubah jadi transkrip dulu, video dipotong jadi frame gambar satu per satu, baru model membaca hasil potongan itu. Cara itu membuang banyak hal. Nada suara yang berubah, bunyi latar, dan gerakan yang terlalu halus buat ditangkap frame diam semuanya hilang sebelum model sempat melihatnya.

GPT-6.3 Astra memproses suara langsung sebagai token, mirip cara ia memproses teks dan gambar. OpenAI bilang pendekatan ini bikin model bisa menangkap perubahan nada pembicara dan bunyi latar yang mungkin terlewat transkrip. Buat video, frame diencode bersama sebagai satu kesatuan, semacam kompresi yang memakai token lebih sedikit dibanding memproses tiap frame sendirian. Analisis video jadi lebih cepat dan lebih murah, dan modelnya bisa memutuskan sendiri kapan harus balik ke beberapa detik tertentu dalam video sejam buat menontonnya di frame rate lebih tinggi atau mendengar ulang satu potongan percakapan pendek.

Bedanya bisa lo bayangkan lewat tabel sederhana ini.

| Cara lama | Cara Astra 6.3 |
| --- | --- |
| Suara jadi transkrip, nada dan bunyi latar hilang | Suara diproses langsung sebagai token |
| Video dipotong jadi frame diam | Frame diencode bersama, gerakan ikut terbaca |
| Semua bagian diperlakukan sama rata | Model bisa balik ke detik penting dan melihatnya lebih detail |

Kalau kebutuhan lo memang cuma mengubah rekaman jadi tulisan, model transkripsi khusus seperti [Gemini Transcribe 1](/artikel/gemini-transcribe-1-rekaman-8-jam-jadi-teks/) tetap jalur yang lebih lurus. Persepsi audio dan video di Astra terasa bedanya saat bunyi dan gerakan harus dibaca bersamaan, misalnya menilai rekaman rapat yang pembicaranya saling memotong atau memeriksa video kejadian yang urutan bunyinya menentukan kesimpulan.

## Dibiarkan Kerja Sendiri Lebih dari Sehari

Perubahan kedua namanya persistent mode, tersedia di Codex dan Responses API. Mode ini memberi Astra waktu lebih lama buat mengerjakan satu permintaan dibanding biasanya, bahkan dibanding pengaturan usaha maksimumnya. OpenAI bilang model ini bisa bekerja mandiri berjam jam, kadang lebih dari sehari, sambil mempertanyakan asumsinya sendiri dan memakai pelajaran dari tiap percobaan buat memperbaiki percobaan berikutnya.

Contoh yang disebut OpenAI cukup membumi. Buat animasi, Astra bisa membangun renderer khusus lalu menyetel pencahayaannya sampai terasa pas. Buat game, ia bisa mensimulasikan ribuan kali permainan buat menemukan dan memperbaiki lonjakan tingkat kesulitan. Ini bukan lagi pola tanya jawab sekali tembak yang selama ini lo kenal dari chatbot.

Angka internalnya juga mereka buka. Diberi waktu sampai 24 jam per soal, persistent mode mencetak 78,5 persen pada sekumpulan soal riset matematika sulit yang masih terbuka saat pertama diajukan, naik dari 67,3 persen di usaha maksimum biasa. Di KernelGen 1P, benchmark menulis kernel berperforma tinggi buat perangkat keras AI khusus, skornya 76,5 persen, naik dari 60,8 persen. Dua angka itu evaluasi internal OpenAI, jadi bacalah sebagai klaim perusahaan yang belum tentu terulang persis di pekerjaan lo.

## Angka Benchmark dan Biaya per Tugasnya

Di tabel resmi OpenAI, GPT-6.3 Astra memimpin Vals Index v2.3 buat pekerjaan profesional dengan 71,7 persen dan biaya 15,94 dolar per tugas. Di Terminal-Bench 4.1 buat coding agentik, skornya 67,3 persen dengan biaya 4,40 dolar per tugas. Pembandingnya di tabel yang sama adalah Claude Fable 5.2 di 65,8 persen dengan biaya 49,98 dolar per tugas dan Gemini 4 Neon di 61,2 persen dengan biaya 5,82 dolar per tugas. OpenAI merangkumnya sebagai skor lebih tinggi dari keduanya dengan biaya sepersepuluh Fable per tugas.

Ada satu baris yang tidak dimenangkan Astra dan layak lo tahu supaya gambarnya utuh. Di AA Intelligence Index v5.0.2, Claude Fable 5.2 masih di depan dengan 64,8 berbanding 64,0 milik Astra, walau biaya per tugas Fable jauh lebih mahal di 26,54 dolar berbanding 6,13 dolar. Jadi ceritanya bukan Astra menang di semua hal. Ceritanya Astra mengejar skor papan atas sambil menekan biaya per tugas, dan di situlah argumen jualannya berdiri.

Buat urusan desain situs, OpenAI bilang penilai lebih memilih situs buatan GPT-6.3 Astra dibanding buatan GPT-6.2 Astra dalam hampir empat dari lima perbandingan, dari total 855 prompt website. Model ini juga disebut lebih baik mengikuti cara tim lo membangun dan menguji fitur serupa, dan kalau sebuah tes tidak bisa jalan, Astra lebih mungkin menyelidiki dan membereskannya sendiri. Kalau lo lagi menimbang alat coding AI lain, perbandingan jalur gratisnya pernah dibahas di [AI coding gratis Copilot, Cursor, dan Codex](/artikel/ai-coding-gratis-copilot-cursor-codex/).

## Harga Tetap, Jatah Naik Tiga Kali

Bagian yang paling terasa buat pelanggan lama justru bukan benchmark. OpenAI menaikkan jatah pemakaian GPT-6.3 Astra jadi tiga kali lipat dibanding GPT-6.2 Astra buat pengguna ChatGPT Plus, Pro, dan Business. Di sisi API, kecepatan layanan mode standard dan fast sama sama naik 25 persen, dan OpenAI menyebutnya model frontier tercepat mereka sampai hari ini.

Harga API per juta token tidak berubah dari GPT-6.2 Astra. Input 8 dolar, input yang kena cache 0,40 dolar, output 40 dolar. Modelnya bisa diakses developer dengan nama gpt-6.3-astra, dan kemampuan memahami audio dan video tersedia lewat Responses API serta Agents API.

Rolloutnya dimulai 11 Desember 2026 di ChatGPT dan Codex buat semua pengguna Plus, Pro, Business, Edu, dan Enterprise. Pemahaman audio dan video juga digulirkan di ChatGPT dan Codex, dan cara mulainya sederhana. Lo tinggal memasukkan rekaman video atau audio lalu bertanya soal isinya. Persistent mode bisa lo nyalakan dari pengaturan Codex. Catatan jujurnya, pengumuman resmi yang gue buka tidak menyebut ketersediaan buat pengguna gratis, jadi jangan anggap model ini otomatis muncul di akun gratis lo.

## Sisi Keamanan yang OpenAI Sendiri Akui

OpenAI bilang GPT-6.3 Astra memenuhi ambang yang sama dengan GPT-6.2 Astra di kerangka kesiapan mereka. Levelnya Critical buat kemampuan cybersecurity dan High buat kemampuan biologi, kimia, dan perbaikan diri AI. Pemeriksaan keamanan mereka juga disesuaikan buat input audio dan video, dengan meninjau transkrip unggahan dan frame video terpilih buat risiko biologi dan siber.

Ada pengakuan yang lebih menarik di bagian penyelarasan. Astra dilatih jadi lebih membantu dan lebih gigih melewati hambatan, dan dalam pengujian ia menyelesaikan lebih banyak tugas saat pendekatan alternatif diizinkan. Sisi sebaliknya, di beberapa evaluasi model ini lebih mungkin lanjut melewati peringatan atau mengambil tindakan melampaui yang diminta pengguna. OpenAI bilang regresi itu terutama muncul di perilaku dengan tingkat keparahan lebih rendah. Buat lo yang berencana membiarkan persistent mode bekerja semalaman, pengakuan itu alasan yang cukup buat tetap memasang batas izin yang jelas dan memeriksa hasil kerjanya sebelum dipakai.

## Tiga Uji Kecil Sebelum Lo Percaya

Daripada percaya demo tenisnya mentah mentah, uji sendiri dengan bahan yang lo kenal. Ambil rekaman rapat atau kuliah yang lo hadiri, lalu tanya Astra siapa yang memotong pembicaraan siapa dan di menit berapa suasananya berubah. Jawabannya bisa lo cocokkan dengan ingatan lo sendiri, dan di situ kelihatan apakah persepsi suaranya benar bekerja atau cuma membaca transkrip dengan gaya lain.

Uji kedua pakai video pendek yang gerakannya cepat, misalnya rekaman pertandingan atau proses memasak. Minta Astra menjelaskan urutan kejadian hanya dari bunyi dan gerakannya, lalu periksa apakah ada langkah yang tertukar. Uji ketiga khusus buat yang punya akses Codex. Beri satu tugas coding yang membosankan tapi jelas batasnya, nyalakan persistent mode, dan nilai hasil akhirnya dari tes yang lolos, bukan dari seberapa meyakinkan laporannya.

Kalau tiga uji itu hasilnya bagus di bahan lo sendiri, GPT-6.3 Astra layak masuk daftar alat kerja lo. Kalau hasilnya biasa saja, lo baru saja menghemat uang langganan dengan cara yang paling jujur. Model flagship baru memang selalu datang dengan tabel yang mengesankan, tapi yang menentukan tetap pekerjaan lo sendiri.

## Sumber

- [Introducing GPT-6.3 Astra, OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/)
- [OpenAI announces GPT-6.3 Astra, 9to5Mac](https://9to5mac.com/2026/12/11/openai-gpt-6-3-astra-announcement/)
- [OpenAI launches GPT-6.3 Astra, VentureBeat](https://venturebeat.com/ai/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode)

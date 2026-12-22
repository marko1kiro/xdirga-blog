---
title: "Rekam Layar dan Live Streaming Gratis Pakai OBS Studio"
seoTitle: "Rekam Layar dan Live Streaming Gratis Pakai OBS Studio"
seoDescription: "OBS Studio gratis dan open source buat rekam layar dan live streaming di Windows, Mac, dan Linux. Ini cara nyusun scene pertama lo sampai siap uji rekam."
description: "OBS Studio gratis dan open source buat rekam layar dan live streaming di Windows, Mac, dan Linux. Ini cara nyusun scene pertama lo sampai siap uji rekam."
category: teknologi
tags: ["obs studio", "rekam layar gratis", "live streaming gratis", "screen recorder", "tutorial video"]
author: xdirga
publishedAt: 2026-12-22T07:08:00+07:00
status: published
featured: false
trending: false
cover: /covers/rekam-layar-live-streaming-gratis-obs-studio.jpg
coverAlt: "Ilustrasi meja kerja dengan laptop menampilkan panel video dan gelombang audio, mikrofon boom dan headphone di sampingnya, cahaya magenta dan cyan di latar teal gelap, tanpa teks dan tanpa karakter"
---

Tombol Start Recording sudah lo tekan, lo ngomong dua menit dengan percaya diri, lalu hasil rekamannya hitam. Atau layarnya muncul, tapi suara lo dobel dan bergema kayak ngomong di kamar mandi. Dua kegagalan itu biasanya bukan karena OBS Studio rusak. Lo cuma belum kenal cara dia menyusun gambar dan suara sebelum tombol itu ditekan.

OBS Studio adalah software gratis dan open source buat rekam video dan live streaming di Windows, Mac, dan Linux. Panduan resminya gue cek pada 22 Desember 2026. Di halaman bantuannya, proyek OBS menyebut software ini bebas dipakai siapa saja untuk alasan apa pun, tanpa watermark, dan boleh dipakai komersial tanpa batasan di bawah lisensi GPLv2. Unduhnya dari situs resmi saja, karena halaman yang sama mengingatkan permintaan membayar OBS adalah penipuan.

## Scene Itu Panggungnya, Source Itu Isinya

Bayangkan scene sebagai satu tampilan utuh yang dilihat penonton, sedangkan source adalah isi yang lo susun di dalam tampilan itu. Layar desktop adalah satu source. Jendela aplikasi adalah source lain. Webcam, gambar, teks, dan capture card juga source. Lo bisa bikin scene sebanyak yang lo mau dan memberi nama yang gampang dibedakan, misalnya pembuka, materi, istirahat, dan penutup.

Urutan source menentukan siapa menutupi siapa. Source yang posisinya lebih atas di daftar akan tampil di atas dan bisa menyembunyikan yang di bawahnya. Itu sebabnya webcam kecil di pojok harus berada di atas tangkapan layar, bukan sebaliknya. Kalau wajah lo hilang padahal kameranya menyala, cek urutan ini dulu sebelum mengutak atik yang lain.

Ini diagram alur buatan gue buat ngebayangin perjalanan gambar dan suara lo di dalam OBS.

| Tahap | Yang terjadi | Contoh di scene tutorial |
| --- | --- | --- |
| Source | OBS mengambil gambar dan suara dari perangkat atau jendela | Layar aplikasi, webcam, mikrofon |
| Scene | Semua source disusun jadi satu tampilan | Layar besar dengan webcam kecil di pojok |
| Output | Tampilan scene dikirim ke tujuan akhir | File rekaman atau layanan streaming |

Saat pertama dibuka, OBS mulai dari scene kosong. Lo menambahkan source lewat tombol tambah di bagian Sources. Buat rekam layar di Windows dan Linux, panduan resminya menyebut Display Capture untuk seluruh desktop dan Window Capture untuk satu jendela. Di macOS namanya macOS Screen Capture. Game Capture khusus Windows buat menangkap game 3D dengan performa tertinggi, sedangkan Video Capture dipakai buat webcam dan capture card.

Pilihan antara seluruh layar dan satu jendela itu bukan soal selera doang. Window Capture lebih aman buat tutorial karena notifikasi pribadi dan jendela lain tidak ikut tampil. Display Capture lebih masuk akal kalau lo memang perlu berpindah antaraplikasi dan penonton harus mengikuti perpindahan itu.

## Wizard Dulu, Angka Belakangan

Kesalahan pemula yang paling mahal adalah menyalin setting orang lain mentah mentah. Komputer lo, resolusi layar lo, dan kecepatan upload lo belum tentu sama dengan komputer orang itu. OBS punya wizard konfigurasi otomatis yang muncul saat pertama kali dijalankan dan bisa dibuka lagi lewat menu Tools. Wizard itu mempertimbangkan tujuan lo, kemampuan hardware lo, dan kondisi jaringan kalau lo mau streaming.

Halaman syarat sistem resminya juga jujur soal batas ini. Komputer yang memenuhi syarat dasar belum tentu sanggup streaming atau merekam dengan lancar, karena kebutuhan prosesor berubah menurut encoder, resolusi, FPS, dan kerumitan scene. Syarat dasarnya sendiri menyebut Windows 10 atau Windows 11 dengan GPU yang kompatibel DirectX 10.1, macOS dengan prosesor Intel atau Apple Silicon dan GPU OpenGL 3.3, serta Linux atau Unix dengan GPU OpenGL 3.3 dan X window system atau Wayland.

Canvas adalah ruang tempat lo menyusun source dan biasanya disamakan dengan resolusi monitor atau game lo. Output adalah resolusi hasil akhir yang dikirim ke rekaman atau stream. Panduan resminya memberi contoh output 720p dan 480p, serta FPS umum 30 atau 60. Streaming 60 FPS bisa jauh lebih membebani sistem dibanding 30 FPS, jadi angka yang lebih besar tidak otomatis lebih bijak buat laptop yang sudah bekerja keras menjalankan aplikasi yang lo rekam.

## Resep Scene Tutorial Pertama Lo

Contoh susunan ini buatan gue sendiri, bukan resep resmi dari OBS. Anggap lo mau merekam tutorial satu aplikasi sambil sesekali menunjukkan wajah lo.

| Scene | Isi source dari atas ke bawah | Kapan dipakai |
| --- | --- | --- |
| Pembuka | Teks judul, gambar latar | Sebelum materi dimulai |
| Materi | Webcam kecil, Window Capture aplikasi | Saat lo menjelaskan langkah |
| Layar penuh | Window Capture aplikasi | Saat detail kecil harus terbaca |
| Penutup | Teks judul, gambar latar | Sesudah materi selesai |

Susunan kayak gini bikin lo tidak perlu menyeret webcam ke sana kemari di tengah rekaman. Lo cukup pindah scene. Buat live, Studio Mode membantu karena lo bisa menyiapkan scene berikutnya di latar tanpa penonton melihat perubahan lo, lalu menukarnya jadi tampilan live dengan transisi. Transisi bawaan yang disebut panduan resminya adalah Fade dan Cut.

Audio secara default diatur menangkap suara desktop dan mikrofon. Meter di Audio Mixer harus bergerak saat lo bicara dan saat aplikasi mengeluarkan suara. Kalau meternya diam atau perangkatnya salah, panduan resminya mengarahkan lo memilih perangkat secara manual di Settings lalu Audio. Di mixer yang sama ada filter per source seperti noise gate, noise suppression, dan gain, jadi suara kipas atau dengung ruangan bisa lo jinakkan dari dalam OBS sebelum masuk rekaman.

Kalau narasi lo nanti mau diganti atau ditambah musik latar, artikel soal [voiceover dan musik AI gratis pakai ElevenLabs dan Suno](/artikel/voiceover-musik-ai-gratis-elevenlabs-suno/) bisa jadi pasangan alur kerja ini. Rekaman bersih tetap fondasinya, karena audio yang berantakan susah diselamatkan di tahap edit.

## Kalau Mau Live, Yang Berubah Cuma Ujungnya

Scene yang sama bisa lo rekam jadi file atau lo kirim langsung ke penonton. Buat streaming, lo memilih layanan yang tersedia di Settings bagian Stream atau memakai Custom Streaming Server, memilih servernya, lalu memasukkan stream key dari layanan itu. Tidak ada server OBS di tengahnya. Koneksi berjalan langsung dari komputer lo ke layanan streaming, contoh yang disebut halaman bantuan resminya adalah Twitch dan YouTube.

Bitrate mengikuti kecepatan upload lo dan batas layanan yang lo pakai, bukan angka sakti dari video tutorial orang lain. Panduan overview resmi OBS memberi contoh batas maksimum 6000 kbps untuk Twitch dan bitrate audio sekitar 160 kbps untuk streaming, atau lebih rendah kalau upload lo kecil. Dua angka itu contoh dari panduan, bukan janji bahwa semua platform dan semua resolusi cocok memakai angka yang sama. Wizard tetap titik mulai yang lebih masuk akal daripada menebak.

Stream key itu kunci masuk ke channel lo, jadi perlakukan seperti kata sandi. Jangan tampilkan di layar saat lo merekam tutorial setting, dan jangan bagikan ke orang yang menawarkan bantuan lewat pesan pribadi. Kebocoran kunci ini berarti orang lain bisa siaran memakai channel lo.

## File Rekaman Jangan Sampai Hilang di Tengah Jalan

Bagian yang sering disepelekan justru format file. Panduan format resmi OBS merekomendasikan MKV buat kebanyakan kasus karena rekaman yang terputus, misalnya listrik mati, tetap bisa diputar dan dipulihkan. MKV juga mendukung semua kombinasi codec yang mungkin di OBS Studio. Kekurangannya, dukungan di software editing kurang bagus sehingga file kadang perlu di remux dulu sebelum diedit.

MP4 dan MOV biasa butuh finalisasi supaya bisa diputar. Kalau penulisan file terputus, hasilnya mungkin tidak bisa dipulihkan, dan karena itu panduan resminya tidak merekomendasikan merekam langsung ke format tersebut. Tabel di panduan yang sama juga mencantumkan Hybrid MP4 sebagai default Windows dan Linux serta Hybrid MOV sebagai default macOS, yang menggabungkan ketahanan file terfragmentasi dengan kompatibilitas file biasa. Jadi jangan hafalkan satu nama format sebagai aturan mutlak. Cek pengaturan Recording Format di OBS lo, lalu pilih berdasarkan risiko yang paling lo takuti, kehilangan file atau repot mengonversi.

Buat kualitas rekaman, preset yang disebut panduan resminya adalah Same as stream, High Quality, Indistinguishable Quality, dan Lossless. Hardware encoder yang disebut antara lain QuickSync, NVENC, dan AMD VCE bila tersedia. Panduan formatnya menyarankan hardware encoder terbaik yang tersedia buat rekaman lokal kualitas tinggi, dengan urutan AV1 lalu HEVC lalu H.264, ditemani AAC bitrate tinggi atau audio lossless. H.264 sendiri adalah codec default OBS dan menurut panduan itu untuk kebanyakan layanan streaming saat ini satu satunya codec yang didukung.

Sesudah rekaman jadi, lo bisa lanjut mengeditnya pakai [DaVinci Resolve gratis tanpa langganan](/artikel/edit-video-gratis-davinci-resolve-tanpa-langganan/). Kalau rekaman lo berisi penjelasan panjang dan lo butuh naskah atau bahan subtitle, [transkripsi rekaman jadi teks gratis pakai Whisper](/artikel/transkripsi-rekaman-jadi-teks-gratis-pakai-whisper/) bisa mengubah suaranya jadi teks yang tinggal lo rapikan.

## Uji Enam Puluh Detik Sebelum Rekaman Beneran

Panduan resmi OBS sangat menganjurkan tes beberapa menit sebelum stream atau rekaman pertama. Versi ringkas buatan gue adalah uji enam puluh detik dengan kriteria lulus yang jelas. Rekam sambil bicara, pindah scene sekali, lalu putar ulang hasilnya sampai selesai.

Periksa tiga hal dari putaran ulang itu. Gambar yang tampil harus jendela yang memang mau lo tunjukkan, bukan desktop penuh berisi hal pribadi. Suara lo harus muncul sekali, jelas, dan tidak kalah keras dari suara aplikasi. Perpindahan scene harus terjadi di momen yang lo inginkan, bukan sesudah lo selesai bicara. Kalau satu saja gagal, perbaiki di scene atau mixer, lalu ulangi uji yang sama. Jangan lanjut merekam materi panjang dengan harapan masalahnya hilang sendiri.

OBS memang terasa besar buat kebutuhan yang sangat sederhana, misalnya merekam satu jendela sekali sebulan tanpa webcam dan tanpa pindah tampilan. Perekam bawaan sistem operasi bisa cukup buat kasus itu. Nilai OBS muncul saat lo butuh menyusun beberapa tampilan, mengatur suara per source, lalu memilih hasil akhirnya mau jadi file atau siaran langsung dari susunan yang sama. Begitu kebutuhan lo sampai di titik itu, studio kecil ini sudah menunggu di laptop lo tanpa biaya lisensi.

## Sumber

- [OBS Project, situs resmi](https://obsproject.com/)
- [OBS Help Portal](https://obsproject.com/help)
- [OBS Quick Start Guide](https://obsproject.com/kb/quick-start-guide)
- [OBS Studio Overview Guide](https://obsproject.com/kb/obs-studio-overview)
- [OBS System Requirements](https://obsproject.com/kb/system-requirements)
- [OBS Audio and Video Formats Guide](https://obsproject.com/kb/audio-video-formats-guide)

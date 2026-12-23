---
title: "ZONOS3-Small Rilis, Satu Model Audio Open Weight"
seoTitle: "ZONOS3-Small Rilis, Satu Model Audio Open Weight"
seoDescription: "ZONOS3-Small dari Zyphra menyatukan suara, transkrip, dan pemahaman audio dalam satu model Apache 2.0. Cek ukuran aslinya sebelum lo ikut heboh."
description: "ZONOS3-Small dari Zyphra menyatukan suara, transkrip, dan pemahaman audio dalam satu model Apache 2.0. Cek ukuran aslinya sebelum lo ikut heboh."
category: berita
tags: ["zonos3-small", "model audio ai", "text to speech gratis", "open weight", "zyphra"]
author: xdirga
publishedAt: 2026-12-23T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/zonos3-small-model-audio-open-weight-apache-2-0.jpg
coverAlt: "Mikrofon studio dan headphone di meja teal gelap dengan gelombang suara magenta dan cyan mengalir ke laptop, tanpa teks dan tanpa karakter"
---

Nama Small di model ini jangan lo baca sebagai kecil. ZONOS3-Small yang dirilis Zyphra pada 22 Desember 2026 membawa 61 miliar parameter total, dan angka itu langsung menaruhnya di kelas server. Yang membuatnya layak dibahas bukan cuma ukurannya. Satu model ini dirancang buat bicara, mendengar, lalu menjawab pertanyaan soal audio yang baru saja dia dengar.

Lisensinya Apache 2.0 dan bobotnya tersedia di Hugging Face, dengan runtime di GitHub dan akses API lewat Zyphra Inference Cloud. Buat lo yang selama ini menyambung layanan suara, layanan transkrip, dan model bahasa jadi satu rangkaian, tawaran menyatukan semuanya dalam satu checkpoint terdengar masuk akal. Syaratnya satu, lo harus paham dulu harga perangkat kerasnya.

## Angka 61 Miliar Itu Dibaca Begini

ZONOS3-Small memakai arsitektur Mixture of Experts dengan 256 expert, dan hanya 8 expert yang aktif buat tiap token. Hasilnya 3,9 miliar parameter aktif dari total 61 miliar. Angka aktif itu menjelaskan beban hitung per token. Dia tidak menjelaskan memori yang harus lo siapkan, karena seluruh expert tetap harus tinggal di memori supaya bisa dipanggil kapan pun dibutuhkan.

Zyphra sendiri menulis hitungan kasarnya dengan cukup terang. Pada presisi bf16 penuh, backbone model ini berjalan tersebar di dua GPU H100 dan codec audionya menempati GPU ketiga. Kalau expertnya diturunkan ke 8 bit, bobotnya menyusut jadi 58 GB dan modelnya bisa jalan di satu H100 atau GPU lain berkapasitas 80 GB.

| Cara menjalankan | Yang lo siapkan | Cocok buat siapa |
| --- | --- | --- |
| Presisi bf16 penuh | Dua H100 buat backbone plus satu GPU buat codec | Tim yang memang mengoperasikan server GPU |
| Expert 8 bit | Bobot 58 GB di satu GPU 80 GB | Pengembang yang menyewa atau punya GPU server |
| API Zyphra Inference Cloud | Akun dan panggilan API, tanpa GPU sendiri | Lo yang mau menguji dulu sebelum berkomitmen |
| HP dan laptop | Bukan jalur model ini | Pakai ZONOS3-Mini kata Zyphra sendiri |

Tabel itu ringkasan buatan gue dari angka resmi Zyphra, bukan janji performa di perangkat lo. Poin pentingnya sederhana. Kata Small di sini relatif terhadap keluarga modelnya, bukan terhadap laptop yang sedang lo pakai membaca artikel ini.

## Arah Suara Ditulis, Bukan Diputar Lewat Kenop

Pendahulu model ini, ZONOS3-Mini, terkenal karena bisa melakukan voice cloning secara real time di HP. Zyphra mengakui Mini menukar sebagian kealamian suara demi kontrol atas aksen, tempo, dan emosi. Small mengambil resep yang sama, menaikkan parameter aktifnya sekitar 40 kali lipat, lalu memindahkan kontrol suaranya ke dalam prompt.

Artinya suara bisa dikloning dari satu atau beberapa klip referensi, atau dirancang murni dari deskripsi tertulis. Cara penyampaiannya mengikuti arahan yang lo tulis di system prompt dan tag sisipan di tengah naskah, misalnya tag tawa atau suara latar. Satu permintaan bahkan bisa membawa sampai 240 detik audio referensi yang terbagi ke beberapa klip dan pembicara.

Biar kebayang, ini contoh prompt buatan gue sendiri mengikuti pola yang dijelaskan Zyphra. Contoh ini bukan kutipan dari halaman resmi dan belum gue uji ke modelnya.

```text
System: Suara perempuan dewasa, dekat ke mikrofon, tempo santai,
ruangan senyap seperti studio kecil.
Naskah: [tertawa kecil] Oke, bagian ini memang kedengaran ribet.
[berhenti sebentar] Kita urai pelan pelan saja.
```

Buat pembuat agen suara, pola begini menarik karena model bahasa di tengah rangkaian memang sudah menulis teks. Sekarang teks yang sama sekalian bisa membawa arahan bunyinya. Lo tidak lagi mengatur tiga kenop terpisah buat emosi, tempo, dan suasana ruangan.

## Transkripnya Ikut Mendengar Cara Orang Bicara

Arah sebaliknya juga digarap serius. Model ini dilatih buat text to speech, pengenalan suara, transkrip bertanda, terjemahan ucapan, tanya jawab audio, pembuatan caption, sampai generasi bunyi. Transkripnya bisa lo minta membawa keterangan pembicara, cara penyampaian, emosi, napas, dan bunyi latar di dalam kurung siku.

Kemampuan itu membuka alur kerja yang selama ini janggal. Rekaman rapat biasanya berubah jadi teks polos dan semua nada bicaranya hilang. Di sini nada itu bisa ikut tercatat, lalu transkrip yang sama secara teori bisa dimainkan ulang dengan penyampaian yang mirip aslinya. Zyphra memamerkan pola bolak balik itu di halaman rilisnya, dan menurut gue justru di situlah beda paling terasa dibanding layanan transkrip biasa.

Skor yang dipamerkan Zyphra juga tinggi, tapi baca sebagai klaim pabrikan. Di benchmark buatan mereka sendiri, ZTTS2-Eval, model ini mencatat word error rate 4,84 persen pada set bersih 35 bahasa dan 2,52 persen pada gabungan Inggris dan Mandarin. Di papan peringkat Open ASR milik Hugging Face, Zyphra menyebut model ini peringkat ketiga rata rata pada kategori multibahasa dan yang teratas di antara model terbuka. Angka itu belum diuji ulang oleh blog ini, jadi jangan lo jadikan patokan tunggal buat keputusan produksi.

## Statusnya Masih Checkpoint Dasar

Satu kalimat di halaman resmi yang jangan sampai kelewat adalah status rilisnya. ZONOS3-Small yang terbit sekarang adalah base checkpoint, dan versi hasil post training dijanjikan menyusul tanpa tanggal pasti. Buat peneliti dan pengembang, itu justru undangan buat mengutak atik. Buat lo yang butuh layanan suara stabil buat pelanggan besok pagi, itu tanda buat menunggu atau menguji lewat API dulu dengan beban kecil.

Zyphra juga terang terangan soal pembagian tugas di keluarganya. Small adalah model server. Buat browser, HP, dan laptop, mereka tetap menunjuk ZONOS3-Mini beserta runtime WebGPU dan GGML miliknya. Kejujuran semacam itu membantu, karena godaan terbesar model open weight adalah mengunduhnya dulu baru sadar perangkatnya tidak sanggup.

Kalau lo penasaran, urutan paling waras menurut gue begini. Dengarkan dulu contoh suara dan transkrip di halaman resmi Zyphra, lalu nilai apakah kontrol lewat prompt itu memang menyelesaikan masalah lo. Sesudah itu baru putuskan jalurnya, API buat uji cepat atau GPU server buat kendali penuh. Yang jelas jangan mulai dari mengunduh 58 GB bobot ke laptop yang memorinya saja tidak sampai segitu.

Buat konteks yang lebih luas, model suara seperti ini nyambung dengan bahasan [voiceover dan musik AI gratis](/artikel/voiceover-musik-ai-gratis-elevenlabs-suno/) yang pernah terbit di blog ini, terutama soal lisensi dan batas paket gratis. Kalau lo mau melihat model terbuka lain yang bisa dicoba tanpa server sendiri, panduan [mencoba ribuan model AI di Hugging Face Spaces](/artikel/hugging-face-spaces-coba-ribuan-model-ai-gratis/) adalah pintu masuk yang jauh lebih ringan.

## Sumber

- [ZONOS3-Small, halaman resmi Zyphra](https://www.zyphra.com/our-work/zonos3-small)

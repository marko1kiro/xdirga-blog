---
title: "Qwen-Audio-4 Rilis, Dengar Sambil Bicara dan Transkripsi 153 Bahasa"
seoTitle: "Qwen-Audio-4 Rilis, Dengar Sambil Bicara dan Transkripsi 153 Bahasa"
seoDescription: "Qwen-Audio-4 dirilis Alibaba 30 Desember 2026 sebagai tiga model suara lewat API. Live bisa dengar sambil bicara, TTS mendukung 138 bahasa, ASR mentranskripsi 153 bahasa."
description: "Qwen-Audio-4 dirilis Alibaba 30 Desember 2026 sebagai tiga model suara lewat API. Live bisa dengar sambil bicara, TTS mendukung 138 bahasa, ASR mentranskripsi 153 bahasa."
category: berita
tags: ["qwen-audio-4", "alibaba", "model suara ai", "transkripsi ai", "text to speech"]
author: xdirga
publishedAt: 2026-12-31T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/qwen-audio-4-dengar-sambil-bicara-transkripsi-153-bahasa.jpg
coverAlt: "Gelombang suara bercahaya magenta dan cyan yang saling menyilang di atas latar teal gelap bersama mikrofon dan panel transkrip kosong tanpa teks dan tanpa karakter"
---

Coba lo ingat asisten suara terakhir yang lo ajak bicara. Lo selesai ngomong, dia diam sebentar, lalu menjawab panjang lebar. Kalau lo menyela di tengah, dia biasanya berhenti total atau malah tetap jalan seperti radio rusak. Qwen-Audio-4 yang dirilis Alibaba pada 30 Desember 2026 mencoba membuang pola giliran kaku itu.

Keluarga ini datang sebagai tiga model terpisah yang semuanya berjalan di cloud lewat API. Live menangani percakapan suara langsung. TTS mengubah teks jadi ucapan sekaligus meniru suara dari contoh. ASR mengubah ucapan jadi teks dengan label siapa yang bicara. Tidak ada bobot yang bisa lo unduh saat rilis, jadi tidak ada versi lokal dan tidak ada mode offline.

## Menyela Itu Fitur, Bukan Gangguan

Bagian paling menariknya ada di Live. Halaman resmi QwenCloud menyebut model ini full duplex secara bawaan, artinya dia bisa menerima ucapan lo sambil tetap mengeluarkan suara. Dia membaca konteks percakapan, intonasi, dan jeda buat membedakan lo yang lagi mikir keras, lo yang sekadar mengiyakan, lo yang menambah info, dan lo yang memang sengaja menyela. Dia bahkan bisa menyela balik saat merasa perlu masuk.

Di belakang percakapan itu ada dua lapis kerja. Model suara di depan menangani obrolan dan permintaan sederhana. Model penalaran di belakang mengerjakan tugas yang lebih berat sambil percakapan tetap jalan. Selama tugas berjalan, lo masih bisa menambah syarat, mengubah permintaan, atau membatalkannya pakai suara. Kemajuan dan hasil tugasnya mengalir balik ke obrolan yang sama.

Alibaba mengklaim Live menempati posisi pertama di lima dari enam metrik benchmark FDB untuk percakapan full duplex, di depan GPT-Live-1.2 dan SeedDuplex. Angka per metriknya tidak diterbitkan dalam liputan rilis, jadi posisi itu masih klaim pembuat yang perlu lo uji di ruangan berisik lo sendiri, bukan vonis final. Live juga mendukung percakapan banyak pihak, dialek, nyanyian, dan permainan peran menurut halaman resminya. Ada mode Standby buat menekan biaya saat koneksi persisten sedang menganggur.

## Suara dan Gaya Akhirnya Dipisah

TTS adalah bagian dengan bukti independen paling kuat di rilis ini. Model ini menghasilkan ucapan dalam 138 bahasa dan 24 dialek, ditambah tujuh aksen Mandarin dan Inggris baru. Identitas suara dipisah dari gaya bicara, jadi satu suara yang sama bisa lo arahkan jadi narator tenang, pembaca berita, atau tokoh yang lagi tertawa tanpa mengganti orangnya. Kontrolnya mencakup durasi, penekanan kata, emosi, sampai bunyi sisipan seperti tawa dan helaan napas di titik tertentu.

Di papan Artificial Analysis yang memakai penilaian pendengar buta, Qwen-Audio-4-TTS memimpin kategori suara penyedia dengan Elo 1.370, hanya lima poin di depan pendahulunya sendiri di angka 1.365. Selisih sekecil itu praktis seri. Di kategori suara kloning terkontrol, dia memimpin dengan Elo 1.274 di depan MOSS-TTS-2.0-Pro-Preview di angka 1.245. Alibaba juga melaporkan tingkat kesalahan karakter 2,16 persen untuk Mandarin dan kesalahan kata 3,69 persen untuk Inggris di evaluasi DRAMA-Eval mereka sendiri. Itu hasil uji pembuat, jadi perlakukan sebagai klaim.

Kalau kebutuhan lo cuma voiceover buat konten, bandingkan dulu dengan pilihan yang sudah ada lewat artikel [voiceover dan musik AI gratis ElevenLabs dan Suno](/artikel/voiceover-musik-ai-gratis-elevenlabs-suno/). Qwen-Audio-4-TTS baru terasa beda saat lo butuh satu suara yang sama tampil dalam banyak gaya dan banyak bahasa sekaligus.

## Transkrip yang Tahu Siapa Bicara Apa

ASR menutup segitiganya. Model ini mentranskripsi 153 bahasa dan memisahkan pembicara secara langsung, lengkap dengan label pembicara dan penanda waktu. Buat rapat banyak orang, hasil transkripnya datang sudah rapi soal siapa bilang apa, termasuk sahutan pendek dan ucapan yang tumpang tindih. Ada versi streaming terpisah yang mengembalikan teks sebagian selagi audio masih masuk, cocok buat takarir langsung.

Detail yang sering menentukan hasil akhir adalah kosakata khusus. Lo bisa menyerahkan nama orang, nama produk, dan istilah teknis sebagai hotwords supaya tidak salah dengar jadi kata lain. Konteks transkrip sebelumnya dan konteks visual seperti slide yang lagi tampil juga bisa dipakai buat mengunci istilah yang sulit ditangkap dari audio saja. Alibaba mengklaim rata rata tingkat kesalahan di 16 bahasa kunci turun 42,2 persen dari generasi sebelumnya. Lagi lagi itu angka pembuat, dan belum ada rincian per bahasa yang diterbitkan, termasuk buat Bahasa Indonesia.

Buat pembanding yang bisa jalan di komputer lo sendiri tanpa API, artikel [transkripsi rekaman jadi teks gratis pakai Whisper](/artikel/transkripsi-rekaman-jadi-teks-gratis-pakai-whisper/) masih jadi jalur paling masuk akal. ASR berbayar seperti ini menang di label pembicara dan kecepatan streaming, bukan di privasi rekaman.

## Meterannya Beda di Tiap Model

Harga yang tercantum di QwenCloud memakai satuan berbeda buat tiap model. Live dihitung per durasi sesi aktif, Standby lebih murah, TTS per karakter teks, dan ASR per durasi audio. Di Tiongkok, harga awal Live dilaporkan mulai 0,18 yuan per menit. Akses wilayahnya perlu lo cek ke endpoint yang benar benar lo pakai, karena liputan awal menyebut ketersediaan API terbatas dan daftar harga global tidak otomatis berarti akun lo bisa mengaksesnya dari Indonesia.

Dari tarif tercantum itu gue hitung skenario pemakaian sebulan buat tim kecil. Ini hitungan sendiri dari harga di atas, bukan paket resmi Alibaba.

| Skenario | Hitungan | Total |
| --- | --- | --- |
| Live aktif 60 menit | 60 kali 0,039 dolar AS | 2,34 dolar AS |
| Live Standby 60 menit | 60 kali 0,0195 dolar AS | 1,17 dolar AS |
| Transkripsi ASR 60 menit | 60 kali 0,0018 dolar AS | 0,108 dolar AS |
| TTS 100 ribu karakter | 10 kali 0,20 dolar AS | 2,00 dolar AS |

Angka transkripsinya memang terlihat sangat murah, tetapi meteran Live yang jalan per menit adalah tempat anggaran biasanya bocor. Asisten suara yang dibiarkan terhubung seharian tanpa mode Standby akan terus menagih walau tidak ada yang bicara. Pola aman buat pengembang kira kira seperti ini, ilustrasi alur dari perilaku Standby yang terdokumentasi, bukan salinan resmi.

```python
sesi = buka_sesi_live(model="qwen-audio-4-live")
sesi.atur_mode("aktif")
while ada_pengguna_bicara():
    sesi.dengarkan_dan_jawab()
sesi.atur_mode("standby")
```

Intinya sederhana. Turunkan mode begitu ruangan kosong, naikkan lagi saat ada yang bicara, dan catat durasi aktif per sesi supaya tagihan tidak jadi kejutan akhir bulan.

## Chip Sendiri Ikut Nongol di Cerita

Ada cerita perangkat keras yang diselipkan di rilis ini. Sebagian pelatihan lanjutan Qwen-Audio-4 dikerjakan di chip Zhenwu 810 buatan unit T-Head milik Alibaba sendiri, melatih model bahasa dan model akustik bersamaan. Alibaba tidak menyebut berapa porsi total pelatihan yang ditangani chip itu, dan pelatihan lanjutan hanya satu tahap dari keseluruhan proses. Jadi ini sinyal arah, bukan bukti mereka sudah lepas dari chip luar sepenuhnya.

Buat lo sebagai pengguna, pertanyaan penentunya bukan papan peringkat. Coba tiga hal ini sebelum komitmen. Pertama, sela Live di tengah jawaban panjang dan lihat apakah dia menangkap maksud lo atau cuma berhenti. Kedua, transkripsikan rekaman rapat asli lo yang berisik dan periksa label pembicaranya. Ketiga, hasilkan satu paragraf Bahasa Indonesia pakai TTS dan dengarkan apakah nadanya masih terdengar seperti orang membaca daftar belanja. Kalau tiga uji itu lolos di materi lo sendiri, keluarga model ini layak masuk daftar pendek. Kalau tidak, lo baru saja menghemat biaya langganan dengan mengetahuinya dari uji kecil, bukan dari brosur.

Sumber bacaan lo bisa mulai dari [halaman resmi Qwen-Audio-4-Live di QwenCloud](https://www.qwencloud.com/models/qwen-audio-4-live), [liputan Tao Media soal rilis dan harga tercantumnya](https://www.tao.media/alibaba-launches-qwen-audio-4-for-full-duplex-voice-agents-speech-generation-and-transcription/), dan [ulasan OpenSoz yang menandai mana klaim pembuat dan mana bukti independen](https://blog.opensoz.com/ai/alibaba-qwen-audio-4-live-full-duplex-tts-138-languages-asr-153-languages/).

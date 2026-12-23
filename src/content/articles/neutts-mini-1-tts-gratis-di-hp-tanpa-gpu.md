---
title: "NeuTTS Mini 1, Suara AI 80 MB yang Jalan di HP Lo"
seoTitle: "NeuTTS Mini 1, Suara AI 80 MB yang Jalan di HP Lo"
seoDescription: "NeuTTS Mini 1 dari Neuphonic mengubah teks jadi suara langsung di perangkat, tanpa GPU dan tanpa PyTorch. Cek bahasa dan lisensinya dulu sebelum lo pasang."
description: "NeuTTS Mini 1 dari Neuphonic mengubah teks jadi suara langsung di perangkat, tanpa GPU dan tanpa PyTorch. Cek bahasa dan lisensinya dulu sebelum lo pasang."
category: berita
tags: ["neutts mini 1", "text to speech gratis", "voice cloning", "ai di hp", "neuphonic"]
author: xdirga
publishedAt: 2026-12-23T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/neutts-mini-1-tts-gratis-di-hp-tanpa-gpu.jpg
coverAlt: "HP dan mikrofon studio di meja teal gelap dengan gelombang suara magenta dan cyan mengalir keluar, tanpa teks dan tanpa karakter"
---

Bayangin aplikasi di HP lo membacakan teks dengan suara yang enak didengar, tanpa internet, tanpa menunggu server orang lain menjawab. Itu janji yang dibawa NeuTTS Mini 1, model text to speech yang dirilis Neuphonic pada 22 Desember 2026. Ukuran unduhannya cuma 80 MB dan dia jalan di prosesor biasa, tanpa GPU dan tanpa PyTorch.

Buat lo yang selama ini mengandalkan layanan suara berbasis cloud, angka 80 MB itu terasa janggal. Model suara biasanya identik dengan server besar atau langganan bulanan. Yang satu ini justru dirancang buat tinggal di HP, laptop, dan server kecil, lalu bekerja di tempat tanpa mengirim teks lo ke mana mana.

## Sembilan Bahasa, dan Satu Kabar yang Perlu Lo Tahu Dulu

NeuTTS Mini 1 bicara dalam sembilan bahasa, yaitu Inggris, Prancis, Jerman, Spanyol, Portugis, Italia, Korea, Mandarin, dan Jepang. Bahasa Indonesia belum masuk daftar itu. Jadi kalau kebutuhan lo adalah voice over berbahasa Indonesia, model ini belum jadi jawaban hari ini, secepat apa pun dia bekerja.

Yang tetap menarik buat dicoba adalah cara dia membaca teks mentah. Angka, tanggal, jam, dan harga dibacakan penuh sesuai cara bahasa tersebut mengucapkannya, jadi lo tidak perlu mengeja semuanya manual sebelum teks masuk. Audionya keluar sebagai mono 24 kHz dan mengalir sambil sisa kalimat masih dibuat, lengkap dengan penanda waktu tiap kata buat kebutuhan caption atau highlight teks yang sedang dibacakan.

## Seberapa Cepat di HP Beneran

Neuphonic menguji model ini di 65 HP asli lewat layanan TestMu pada 17 sampai 18 Desember 2026, melawan Phonon 40M dan Kokoro 82M. Semua angka di bawah ini hasil pengukuran Neuphonic sendiri, jadi bacalah sebagai klaim pembuatnya yang belum direproduksi pihak independen.

| Mesin suara | Suara pertama terdengar di Android | Faktor waktu nyata | Memori puncak |
| --- | --- | --- | --- |
| NeuTTS Mini 1 | 47 milidetik | 0,095 | 206 MB |
| Phonon 40M | 209 milidetik | 0,193 | 262 MB |
| Kokoro 82M | 2.752 milidetik | 1,081 | 673 MB |

Angka Android itu median dari 43 HP, dengan lima kalimat bahasa Inggris pendek per pengujian. Di iPhone, median suara pertama terdengar ada di 19 milidetik melawan 147 milidetik milik Phonon. Faktor waktu nyata 0,095 artinya membuat suara jauh lebih cepat daripada durasi suaranya sendiri, dan itulah yang membuat obrolan terasa nyambung, bukan patah patah menunggu.

Di balik angka itu, model suaranya sendiri sekitar 37 juta parameter dengan decoder audio sekitar 10,7 juta parameter. Neuphonic juga mengklaim posisi pertama di Open TTS Leaderboard per 22 Desember 2026 untuk sembilan bahasanya, dengan rata rata error 2,36 persen memakai suara bawaan dan 1,94 persen memakai suara hasil cloning. Klaim peringkat itu datang dari model card resminya, jadi anggap saja sebagai laporan pembuatnya sampai lo melihat papan peringkatnya sendiri.

## Suara Bawaan dan Cloning dari Rekaman Pendek

Ada 22 suara bawaan yang bisa langsung lo pakai, tersebar di sembilan bahasa tadi. Kalau lo mau suara sendiri, cloningnya juga jalan di perangkat dari rekaman 5 sampai 8 detik beserta transkrip persis kata yang diucapkan. Neuphonic menyarankan rekaman mono bersih tanpa noise latar, dan tentu saja hanya mengkloning suara dengan izin pemiliknya.

Jalur paling gampang buat nyoba adalah lewat Python. Paketnya ringan karena cuma butuh tiga library dan sekitar 130 MB di Linux, tanpa menarik PyTorch yang biasanya bikin instalasi membengkak.

```python
from neutts import NeuTTSMini
import soundfile as sf

tts = NeuTTSMini()
wav = tts.infer("It costs $5 on 3 May.", speaker="amelia")
sf.write("speech.wav", wav, tts.sample_rate)
```

Contoh di atas persis dari dokumentasi resmi modelnya. Perhatikan kalimat contohnya, ada harga dan tanggal yang dibiarkan mentah karena modelnya yang mengurus cara membacanya. Buat aplikasi beneran, tersedia juga jalur Swift buat iPhone dan Mac, library Android, serta antarmuka C buat bahasa lain yang bisa memanggil C.

## Syarat Kecil yang Sering Kelewat

Ada tiga hal yang wajib lo cek sebelum jatuh cinta. Pertama, unduhan modelnya lewat Hugging Face dengan akun lo sendiri, lo perlu menerima syarat di halaman model lalu login memakai token baca. Kedua, prosesor Intel dan AMD butuh dukungan AVX2, sedangkan Linux ARM butuh Armv8.2 dengan instruksi dot product dan half precision, contohnya Raspberry Pi 5. Ketiga, lisensinya NeuTTS Open License 1.1, bukan Apache atau MIT, jadi baca dulu isinya sebelum lo pakai buat produk komersial. Bagian voice encodernya sendiri berlisensi Apache 2.0.

Kalau lo butuh arah sebaliknya, mengubah rekaman jadi teks, artikel soal [transkripsi gratis pakai Whisper](/artikel/transkripsi-rekaman-jadi-teks-gratis-pakai-whisper/) masih relevan dibaca berdampingan. Dan buat voice over cloud yang sudah umum dipakai kreator, perbandingannya pernah dibahas di [voice over dan musik AI gratis pakai ElevenLabs dan Suno](/artikel/voiceover-musik-ai-gratis-elevenlabs-suno/).

NeuTTS Mini 1 menunjukkan arah yang jelas, suara AI makin kecil dan makin dekat ke perangkat lo sendiri. Buat pengembang aplikasi berbahasa Inggris atau sembilan bahasa tadi, ini bahan coba yang serius. Buat kebutuhan bahasa Indonesia, simpan dulu namanya dan pantau rilis berikutnya, karena fondasi sekecil ini biasanya cepat menular ke bahasa lain.

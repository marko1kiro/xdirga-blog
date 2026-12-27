---
title: "Edit Audio Gratis Pakai Audacity, Potong Rekaman dan Kurangi Noise"
seoTitle: "Edit Audio Gratis Pakai Audacity, Potong Rekaman dan Kurangi Noise"
seoDescription: "Audacity gratis buat potong rekaman, kurangi noise kipas, atur volume, lalu ekspor MP3 atau WAV buat podcast dan voice over dari laptop lo."
description: "Audacity gratis buat potong rekaman, kurangi noise kipas, atur volume, lalu ekspor MP3 atau WAV buat podcast dan voice over dari laptop lo."
category: teknologi
tags: ["edit audio gratis", "audacity", "kurangi noise rekaman", "potong rekaman", "ekspor mp3 wav", "podcast pemula"]
author: xdirga
publishedAt: 2026-12-27T07:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/edit-audio-gratis-audacity-potong-rekaman-hilangkan-noise.jpg
coverAlt: "Meja edit audio teal gelap dengan headphone, mikrofon meja, gelombang suara magenta dan cyan di layar laptop, tanpa teks dan tanpa karakter"
---

Suara kipas di kamar lo ikut terekam, jeda mikir lo kepanjangan, dan volume kalimat terakhir tiba tiba tenggelam. Rekamannya belum tentu harus dibuang. Tiga masalah itu memang pekerjaan harian editor audio, dan Audacity bisa mengurusnya tanpa lo bayar langganan.

Situs resminya menyebut Audacity selalu gratis buat semua orang dan open source dengan lisensi GNU General Public License. Aplikasinya jalan di desktop Windows, macOS, dan Linux. Tidak ada versi mobile resminya, jadi kalau lo menemukan aplikasi berbayar bernama Audacity di toko aplikasi HP, itu bukan buatan tim Audacity menurut halaman tanya jawab resminya.

## Kenali Dulu Jenis Kotornya

Kesalahan pemula yang paling sering gue lihat adalah menekan semua efek sekaligus. Padahal kotor di rekaman itu beda beda jenisnya, dan obatnya juga beda.

| Bunyi yang mengganggu | Jalan yang masuk akal |
| --- | --- |
| Dengung, desis, atau suara kipas yang stabil | Noise Reduction |
| Klik, letupan kecil, atau bunyi kendaraan lewat | Potong manual atau rekam ulang bagian itu |
| Jeda kosong dan kata yang salah ucap | Seleksi lalu hapus |
| Volume naik turun | Atur volume dan dengarkan ulang utuh |
| Suara orang lain atau musik di belakang | Rekam ulang lebih dekat ke mikrofon |

Manual resmi Audacity menegaskan Noise Reduction memang buat suara latar yang konstan seperti dengung, desis pita, dan suara kipas. Efek itu tidak cocok buat klik dan letupan tersendiri, juga tidak cocok buat bunyi tidak beraturan seperti lalu lintas atau penonton. Tabel di atas gue susun dari batas resmi itu, jadi lo tidak memaksa satu efek mengerjakan semua masalah.

## Alur Edit Pertama yang Aman

Mulai dari salinan file, bukan dari satu satunya rekaman asli lo. Simpan proyeknya, lalu kerjakan urutan ini pelan pelan.

1. Impor rekaman lo, lalu dengarkan sekali dari awal sampai akhir tanpa mengedit apa pun. Tandai di kepala bagian mana yang salah ucap, kepanjangan jedanya, atau ketutup bunyi lain.
2. Potong bagian yang memang tidak dipakai. Audacity resmi menyebut alat editnya mencakup potong, tempel, dan pencampuran volume yang halus.
3. Sisakan beberapa detik yang isinya cuma suara ruangan sebelum lo mulai bicara. Bagian sunyi yang tidak sunyi sunyi amat itu justru bahan penting buat langkah berikutnya.
4. Urus noise sesudah potongan besar beres. Kalau lo membersihkan noise duluan lalu memotong banyak bagian, lo akan mengulang dengar dan mengulang ragu.
5. Atur volume di akhir, sesudah isi rekamannya sudah final. Dengarkan dengan headphone dan sekali lagi lewat speaker HP biar lo tahu bunyinya di telinga pendengar biasa.

Kalau rekaman lo nanti mau jadi teks juga, alurnya nyambung dengan [transkripsi rekaman jadi teks pakai Whisper](/artikel/transkripsi-rekaman-jadi-teks-gratis-pakai-whisper/). Bersihkan audionya dulu, baru transkripsinya punya bahan yang lebih enak dibaca mesin.

## Noise Reduction Tanpa Bikin Suara Lo Jadi Robot

Efek ini bekerja dalam dua langkah. Pertama lo menunjukkan contoh noise murni ke Audacity, kedua lo menerapkan pengurangannya ke bagian yang mau dibersihkan.

Pilih wilayah gelombang yang isinya cuma noise, tanpa suara lo sama sekali. Manual resminya menyebut kebutuhan minimumnya 2048 sampel, atau 0,05 detik pada sample rate 44.100 Hz, dan profil yang lebih panjang hasilnya lebih baik. Sesudah wilayah itu terseleksi, buka efek Noise Reduction lalu tekan Get Noise Profile. Profil itu tidak disimpan saat Audacity ditutup, jadi sesi berikutnya lo perlu membuat profil baru lagi.

Sesudah itu seleksi seluruh bagian yang mau dibersihkan dan buka lagi efek yang sama. Nilai bawaan Noise Reduction adalah 6, Sensitivity bawaannya 6,00 pada skala 0 sampai 24, dan Frequency Smoothing bawaannya 6. Manualnya menyuruh memakai nilai terendah yang sudah cukup menurunkan noise ke tingkat yang bisa diterima. Nilai yang lebih tinggi dari kebutuhan memang membuat noise lebih senyap, tapi audio yang tersisa ikut rusak.

Di sinilah lembar dengar buatan gue kepakai. Ini contoh fiktif buat latihan telinga lo, bukan hasil uji resmi siapa pun.

```text
Versi A tanpa efek
kipas terdengar, suara lo utuh dan jelas

Versi B nilai bawaan
kipas turun, huruf s masih wajar

Versi C nilai dinaikkan jauh
kipas hampir hilang, suara lo tipis dan berair

Keputusan gue
pilih versi paling ringan yang masih enak didengar
```

Ada satu tombol bantu yang sering dilewatkan orang. Pilihan Residue memperdengarkan bunyi yang akan dibuang kalau lo memilih Reduce. Kalau di Residue lo masih mendengar potongan suara lo yang bisa dikenali, manual resminya bilang itu tanda pengaturan lo kemungkinan terlalu tinggi. Turunkan, dengarkan lagi, baru terapkan.

## Ekspornya Pilih Sesuai Tujuan

Audacity bisa impor, ekspor, dan konversi format populer termasuk MP3, M4A, AIFF, FLAC, dan WAV. Klip dari beberapa format berbeda juga bisa digabung dalam satu proyek. Dukungan audionya mencakup 16 bit, 24 bit, dan 32 bit menurut halaman resmi.

Buat kirim dan unggah, MP3 biasanya paling praktis karena ukurannya ringkas. Buat arsip yang mungkin lo edit lagi nanti, simpan juga WAV atau proyek Audacitynya. Kebiasaan sederhana ini menyelamatkan lo dari mengedit ulang file yang sudah terlanjur dikompres berkali kali. Kalau hasil akhirnya mau masuk video, bahasan [edit video gratis pakai DaVinci Resolve](/artikel/edit-video-gratis-davinci-resolve-tanpa-langganan/) bisa jadi pasangan berikutnya, dan kalau lo butuh bahan suara tambahan, [voice over dan musik AI gratis](/artikel/voiceover-musik-ai-gratis-elevenlabs-suno/) membahas jalur lain yang tetap perlu lo periksa lisensinya sendiri.

## Batas Jujur yang Perlu Lo Tahu

Audacity itu kuat buat rekam, potong, bersihkan, dan ekspor. Halaman resminya sendiri jujur bilang Audacity masih kekurangan fitur khas DAW seperti pengeditan MIDI dan instrumen virtual. Jadi buat podcast, voice over, tugas, dan rekaman wawancara, dia pas. Buat produksi musik penuh dengan banyak instrumen virtual, lo akan cepat mentok dan perlu alat lain.

Soal perangkat, Audacity teruji di Windows 10 dan 11, macOS 13 atau lebih baru, dan Linux Ubuntu 22.04, dengan catatan distribusi Linux besar lain diyakini bisa jalan. Audacity 4 mendukung plugin VST3 dan Nyquist di semua platform, LV2 di Linux, dan Audio Unit di macOS. File proyek aup3 dari Audacity 3 juga terbuka langsung di Audacity 4 menurut halaman resminya.

Satu batas lagi yang tidak bisa ditawar efek apa pun. Kalau suara lo kalah keras dari noise, atau frekuensi noise mirip sekali dengan suara lo, manual resminya bilang penghilangan yang memuaskan bisa jadi mustahil. Dekatkan mikrofon, matikan sumber bunyi yang bisa dimatikan, lalu rekam ulang. Itu bukan kalah, itu cara paling murah dapat audio bersih.

## Simpan Tiga File, Bukan Satu

Sesudah editan pertama lo beres, biasakan menyimpan tiga hal. File asli yang belum disentuh, proyek Audacity buat kalau lo mau mengubah keputusan, dan hasil ekspor buat dibagikan. Tiga file itu kelihatan berlebihan di hari pertama, tapi di hari lo salah potong dan baru sadar seminggu kemudian, lo akan berterima kasih ke diri lo sendiri.

Mulai saja dari rekaman pendek satu menit. Potong jedanya, turunkan suara kipasnya pelan pelan, ekspor dua versi, lalu dengarkan bergantian. Telinga lo yang memutuskan, bukan angka di slider.

## Sumber

- [Audacity, halaman resmi](https://www.audacityteam.org/)
- [Audacity, tanya jawab resmi](https://www.audacityteam.org/faq/)
- [Manual Audacity, Noise Reduction](https://manual.audacityteam.org/man/noise_reduction.html)
- [Audacity 4, halaman resmi](https://www.audacityteam.org/audacity-4/)

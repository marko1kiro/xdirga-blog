---
title: "Hy4.1 Flash Open Weight, 220B tapi Aktif 12B"
seoTitle: "Hy4.1 Flash Open Weight, 220B tapi Aktif 12B"
seoDescription: "Tencent merilis Hy4.1 flash open weight pada 24 Desember 2026. Model 220B ini aktif 12B per token, baca teks dan gambar, konteksnya 1.048.576 token."
description: "Tencent merilis Hy4.1 flash open weight pada 24 Desember 2026. Model 220B ini aktif 12B per token, baca teks dan gambar, konteksnya 1.048.576 token."
category: berita
tags: ["hy4.1 flash", "tencent hunyuan", "model open weight", "ai gratis", "konteks 1 juta token"]
author: xdirga
publishedAt: 2026-12-25T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/hy4-1-flash-open-weight-220b-aktif-12b.jpg
coverAlt: "Hamparan kubus kaca redup di meja gelap teal dengan sekelompok kecil kubus magenta dan cyan menyala terang dan seberkas cahaya menuju monitor berlayar kosong, tanpa teks dan tanpa karakter"
---

Model 220 miliar parameter yang cuma menggerakkan 12 miliar parameter setiap token kedengarannya seperti angka yang sengaja dibuat membingungkan. Tencent merilis Hy4.1 flash sebagai open weight pada 24 Desember 2026, dan dua angka itu memang sama sama resmi. Yang pertama ukuran seluruh modelnya. Yang kedua bagian yang benar benar bekerja saat model menulis jawaban buat lo.

Di situlah rilis ini menarik dibaca pelan pelan. Hy4.1 flash bukan model kecil yang menyamar jadi besar, dan bukan pula model raksasa yang semua isinya menyala terus. Dia model campuran ahli yang menerima teks dan gambar, mengeluarkan teks, dan membawa jendela konteks sampai 1.048.576 token. Bobotnya diterbitkan dalam versi presisi penuh dan versi INT4 di Hugging Face, ModelScope, dan AtomGit.

## Angka 220B Itu Isinya Apa Saja

Gue bongkar sendiri komposisinya dari tabel resmi Tencent, karena angka judulnya gampang menipu mata. Hasil hitungan gue begini.

| Bagian model | Ukuran |
| --- | --- |
| Tulang punggung bahasa | 155,5 miliar parameter |
| Tabel Engram | 63,5 miliar parameter |
| Pembaca gambar | 0,43 miliar parameter |
| Pendamping DFly2.1 | 0,85 miliar parameter |
| Jumlah hitungan gue | 220,28 miliar parameter |

Selisih kecil dari angka 220 miliar di judul resmi datang dari pembulatan tiap komponen. Bagian yang paling bikin orang salah sangka adalah Engram. Itu tabel ingatan pola kata yang besar, isinya representasi pasangan dan tigaan kata yang diambil lewat pencarian hash. Dia ikut dihitung dalam total parameter, tetapi cara kerjanya beda dari lapisan bahasa yang berpikir token demi token.

Tulang punggungnya sendiri punya 42 lapisan. Satu lapisan padat di awal, lalu 41 lapisan campuran ahli. Setiap token hanya mengaktifkan 16 dari 512 ahli yang tersedia, ditambah satu ahli bersama. Kalau dijumlahkan dengan pembaca gambarnya, parameter aktifnya 11,73 miliar, lalu Tencent membulatkannya jadi 12 miliar. Jadi biaya jalan model ini lebih dekat ke model 12 miliar daripada ke raksasa 220 miliar, walaupun seluruh bobotnya tetap harus disimpan dan dimuat.

Pola yang sama baru kemarin lo lihat di kubu lain lewat [GLM-5.4 open weight yang bobotnya 780 GB](/artikel/glm-5-4-open-weight-780-gb-loop-transformer/). Bedanya, Tencent menjual rilis ini sebagai kelas flash yang hemat, bukan sebagai model utama terbesar mereka.

## Gambar Ikut Masuk, Teks yang Keluar

Hy4.1 flash membaca teks dan gambar secara bawaan, lalu menjawab dalam teks. Buat pemakaian sehari hari, bentuknya sederhana. Lo bisa memberi tangkapan layar, foto dokumen, atau gambar tampilan aplikasi, lalu meminta model menjelaskan, merangkum, atau mengubahnya jadi teks yang bisa lo olah lagi.

Konteks 1.048.576 token memberi ruang yang sangat longgar buat dokumen panjang dan riwayat kerja agen yang berputar putar. Angka sebesar itu juga gampang jadi pajangan. Konteks panjang hanya berguna kalau model tetap ingat bagian penting di tengah tumpukan, dan soal itu belum ada uji independen yang bisa gue kutip hari ini. Yang bisa gue katakan dengan aman cuma kapasitasnya, bukan kualitas ingatannya di ujung kapasitas.

Sebagai pembanding arah, [Kimi K3.2 Flash dengan konteks 1 juta token](/artikel/kimi-k3-2-flash-model-cepat-konteks-1-juta-token/) menunjukkan kelas cepat sekarang memang berlomba di ukuran jendela yang sama. Tencent masuk lomba itu sambil membuka bobotnya, dan kombinasi itulah yang membuat rilis ini beda dari sekadar pengumuman API baru.

## Kerja Kantoran dan Kendali Komputer

Tencent mengarahkan Hy4.1 flash ke pekerjaan pengetahuan sehari hari. Klaim resminya menyebut model ini jauh lebih kuat dari Hy4 flash saat menyunting slide, mengolah dokumen, dan menangani lembar kerja. Tencent juga menyebut kemampuan membuat tampilan depan dari satu perintah sebagai salah satu lompatan terbesarnya.

Bagian yang paling ramai pasti angka kendali komputernya. Tencent melaporkan tingkat keberhasilan tugas 74,9 persen pada OSWorld 2.1, naik 6,8 poin dari Hy4 flash. Angka itu klaim pembuatnya sendiri dan belum ada evaluasi independen yang mengulanginya. Tencent juga mengakui sendiri bahwa koordinasi banyak aplikasi dan alur kerja profesional khusus masih jadi area perbaikan. Jadi bacalah 74,9 persen itu sebagai janji yang menunggu bukti, bukan vonis akhir.

Harga API resminya disebut sama dengan Hy4 flash. Gue tidak menulis angka dolarnya di sini karena halaman harga resmi Tencent tidak gue buka sesi ini, dan angka harga dari media pihak ketiga tidak cukup kuat buat gue jadikan pegangan dompet lo.

## Menjalankannya Bukan Urusan Laptop

Open weight sering terdengar seperti undangan buat menjalankan model di komputer sendiri. Buat Hy4.1 flash, undangan itu alamatnya server. Resep resmi Tencent untuk vLLM dan SGLang sama sama memakai model INT4 yang disebar ke delapan GPU. Itu resep yang mereka dukung dan mereka uji, jadi angka delapan itu yang perlu lo pegang saat merencanakan perangkat.

Dukungan pustaka Transformers juga belum mendarat di cabang utama saat kartu modelnya terbit. Tencent menulis dukungan itu akan segera digabung, dan untuk sementara pemasangannya lewat commit khusus. Buat tim yang sudah punya server GPU, ini pekerjaan yang masuk akal. Buat lo yang cuma punya laptop, jalur realistisnya tetap API atau layanan pihak ketiga, sambil membaca [panduan menjalankan AI gratis di laptop sendiri pakai Ollama](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) buat model yang ukurannya memang masuk akal di perangkat rumahan.

Ada pendamping kecil bernama DFly2.1 di dalam paketnya. Tugasnya menebak token berikutnya lebih dulu supaya model utama bisa memeriksa tebakan itu secara berkelompok. Tencent menyebut pendamping ini memakai ulang ingatan model utama, jadi biaya tebakannya tetap rendah walau konteksnya panjang. Detail teknisnya rumit, manfaat praktisnya sederhana, yaitu jawaban yang berpotensi datang lebih cepat di server yang sama.

## Lisensi yang Perlu Lo Baca Sebelum Jualan

Hy4.1 flash dirilis di bawah Tencent Hy License. Itu bukan Apache 2.0 dan bukan MIT, walaupun isinya berakar dari keluarga lisensi yang mirip. Ada syarat komersial tambahan buat bisnis penyewaan model berskala besar. Buat lo yang mau memakai model ini di produk berbayar, membaca berkas lisensinya bukan formalitas. Itu bagian dari biaya adopsi, sama pentingnya dengan menghitung GPU.

Kebiasaan membedakan open weight dan open source ini penting. Bobotnya memang bisa lo unduh dan lo jalankan sendiri. Syarat pakainya tetap ditentukan Tencent lewat lisensinya sendiri. Dua hal itu bisa hidup berdampingan tanpa perlu lo sebut yang satu sebagai yang lain.

## Penilaian Gue

Rilis ini layak masuk daftar pantau lo kalau pekerjaan lo banyak berkutat di dokumen, slide, lembar kerja, dan tampilan depan. Ukuran aktif 12 miliar dengan konteks sejuta token dan masukan gambar adalah kombinasi yang masuk akal buat agen kerja, dan bobot terbukanya memberi jalan keluar dari ketergantungan satu API.

Yang belum bisa dinilai hari ini adalah kualitas nyatanya di tangan orang lain. Semua angka kemampuan masih datang dari Tencent, resep resminya menuntut delapan GPU, dan lisensinya perlu dibaca sebelum dipakai jualan. Tunggu uji independen pertama, lalu putuskan dengan kepala dingin. Modelnya sudah terbuka, buru buru tidak akan menambah apa apa.

## Sumber

- [Hy4.1 flash, kartu model resmi Tencent di Hugging Face](https://huggingface.co/tencent/Hy4.1-flash)
- [MonoScoops, Tencent releases Hy4.1 flash open weights](https://www.monoscoops.com/story/tencent-open-weight-ai-model-release-f078ba60/)

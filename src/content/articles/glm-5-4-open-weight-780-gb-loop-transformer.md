---
title: "GLM-5.4 Open Weight, Bobot 780 GB Siap Diunduh"
seoTitle: "GLM-5.4 Open Weight, Bobot 780 GB Siap Diunduh"
seoDescription: "Z.ai menerbitkan bobot GLM-5.4 di Hugging Face pada 23 Desember 2026. Model 754 miliar parameter ini memakai lapisan yang bekerja dua kali."
description: "Z.ai menerbitkan bobot GLM-5.4 di Hugging Face pada 23 Desember 2026. Model 754 miliar parameter ini memakai lapisan yang bekerja dua kali."
category: berita
tags: ["glm-5.4", "z.ai", "open weight", "model ai gratis", "loop transformer"]
author: xdirga
publishedAt: 2026-12-24T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/glm-5-4-open-weight-780-gb-loop-transformer.jpg
coverAlt: "Deretan server gelap dengan cincin cahaya magenta dan cyan yang berputar dua kali di atasnya, tanpa teks dan tanpa karakter"
---

Ada unduhan yang ukurannya lebih besar dari isi laptop kebanyakan orang, dan sejak 23 Desember 2026 unduhan itu bisa lo ambil gratis. Z.ai menerbitkan bobot GLM-5.4 di Hugging Face, menepati janji lama mereka soal membuka bobot sesudah penguatan keamanan selesai. Repo resminya mencatat sekitar 754 miliar parameter dengan total berkas kurang lebih 780 GB.

Angka segitu langsung memberi tahu kelasnya. Ini bukan model buat dicoba iseng di laptop gaming. Ini model kelas pusat data yang kebetulan pintunya dibuka buat siapa saja. Justru di situ beritanya menarik, karena yang dibuka bukan model kecil sisa, melainkan model utama Z.ai sendiri.

## Lapisan yang Sama, Bekerja Dua Kali

Biasanya tiap lapisan Transformer bekerja sekali buat tiap token yang lewat. GLM-5.4 mengubah pola itu. Sebanyak 28 lapisan dari model dasar GLM-5 dijalankan dua putaran, jadi jaringan yang tersimpan di memori tetap sama besarnya, tetapi kedalaman prosesnya bertambah.

Biar gampang dibayangkan, ini diagram buatan gue sendiri dari penjelasan resmi Z.ai, bukan gambar dari halaman mereka.

```text
token masuk
   |
   v
lapisan awal  ->  28 lapisan tengah  ->  putaran kedua 28 lapisan yang sama
                                            |
                                            v
                                      lapisan akhir -> token keluar
```

Dua putaran itu tidak bekerja dengan cara yang sama persis. Kata Z.ai, putaran pertama membangun konteks besar dan menulis perubahan dengan hati hati, lalu putaran kedua memakai keadaan itu buat mempertajam hasil. Ada gerbang kecil per token yang mengatur seberapa banyak tiap putaran boleh menulis ulang.

Satu hal lagi yang mereka tekankan, model ini tidak dilatih dari nol dengan pola loop. Mereka mengambil model dasar yang sudah jadi, lalu melatihnya lanjut sampai terbiasa bekerja dua putaran. Menurut pengakuan mereka sendiri, model loop yang dilatih dari awal masih kalah dari model biasa pada anggaran latih yang sama.

## Kenapa Ukurannya Tetap 780 GB

Pertanyaan wajarnya begini. Kalau lapisannya dipakai ulang, kenapa unduhannya tetap raksasa. Jawabannya karena yang dihemat itu jumlah lapisan tambahan, bukan ukuran model dasarnya. Model dasarnya sendiri sudah berada di kelas 750 miliar parameter, dan bobot sebanyak itu tetap harus tinggal di memori mesin yang menjalankannya.

Hitungan kasar buatan gue biar angkanya terasa. Unduhan 780 GB lewat koneksi 100 Mbps yang stabil penuh butuh waktu sekitar 17 jam lebih, itu pun belum menghitung gangguan di tengah jalan. Di penyimpanan, satu salinan bobotnya saja sudah memakan sebagian besar SSD 1 TB. Jadi sebelum bicara GPU, urusan mengunduh dan menyimpan saja sudah jadi proyek sendiri.

| Jalur mencoba | Yang lo siapkan | Catatan jujur |
| --- | --- | --- |
| Unduh bobot sendiri | Ruang simpan di atas 780 GB dan mesin kelas server | Kendali penuh, biaya perangkat lo yang tanggung |
| Framework penyajian | SGLang, vLLM, TokenSpeed, atau Transformers | Empat jalur resmi yang disebut model card |
| Layanan Z.ai | Akun di platform mereka | Tanpa unduhan raksasa, tetapi bukan lagi gratis penuh |

Tabel itu ringkasan buatan gue dari model card resmi, bukan daftar harga. Buat kebanyakan pembaca blog ini, jalur ketiga yang realistis, sedangkan bobot terbukanya lebih relevan buat tim yang memang mengoperasikan server GPU.

## Klaim Besar, dan Batas yang Diakui Sendiri

Z.ai menyebut GLM-5.4 sebagai model utama pertama mereka dengan arsitektur Loop Transformer, dan mereka mengklaim tingkat kecerdasannya sebanding model 2 sampai 3 triliun parameter. Baca kalimat itu sebagai klaim pabrikan. Model card resminya tidak memuat tabel benchmark pembanding, dan blog ini belum menguji modelnya sendiri.

Ada dua angka pendukung yang mereka buka. Pada uji terkendali memakai model 30 miliar parameter, versi loop menunjukkan keunggulan jelas dengan tambahan komputasi latih sekitar 10 persen, dan panjang keluaran rata rata turun 10 sampai 14 persen di benchmark seperti GPQA Diamond dan MMLU Pro. Perhatikan batasnya, uji itu berjalan di model 30 miliar, bukan di model penuh yang baru terbit ini.

Mereka juga terang terangan soal kelemahannya. Model ini cenderung terjebak berpikir terlalu panjang, yang mereka sebut marathon thinking. Di layanan mereka sendiri, kecepatannya diklaim sampai 200 token per detik di jam sepi dan 70 sampai 80 token per detik saat beban puncak. Angka itu menggambarkan infrastruktur Z.ai, bukan janji buat mesin siapa pun yang mengunduh bobotnya.

Arah besarnya mereka namai Generalized Coding. Idenya, kemampuan menulis kode jadi fondasi buat tugas yang jauh lebih luas, dari membuat dan menyunting video, membangun game utuh, sampai pemodelan 3D dan desain mekanik. Contoh contoh itu dipamerkan di blog resmi mereka, dan semuanya tetap contoh pilihan pabrikan.

## Lisensinya Berubah di Hari yang Sama

Bagian yang gampang kelewat justru ada di berkas lisensi. Bobot ini terbit di bawah lisensi buatan Z.ai sendiri, bukan MIT dan bukan Apache. Isinya longgar buat kebanyakan orang. Lo boleh memakai, menyalin, mengubah, menyebar, menjual, sampai melatih ulang modelnya, selama pemberitahuan hak cipta dan izinnya ikut disertakan.

Satu syarat menyasar pemain besar. Kalau lo atau perusahaan afiliasi lo menjalankan bisnis Model as a Service, maksudnya memberi pihak lain akses inferensi atau pelatihan lewat API, dan pendapatan gabungannya melewati 1 miliar dolar AS dalam 12 bulan berurutan, lo wajib lolos peninjauan keamanan Z.ai sebelum memakai model ini buat tujuan komersial apa pun.

Yang membuat syarat itu jadi berita, ambangnya berubah pada hari rilis juga. Unggahan awal memasang ambang 10 miliar dolar AS, lalu sekitar empat jam kemudian berkas lisensinya diperbarui dan ambangnya turun jadi 1 miliar dolar AS. Buat pengguna biasa dan usaha kecil, perubahan itu tidak terasa. Buat penyedia layanan model besar, garisnya baru saja digeser sepuluh kali lebih dekat.

Jadi cara membaca rilis ini menurut gue sederhana. Pintunya benar benar dibuka, dan yang ada di balik pintu itu model utama, bukan versi sisa. Tetapi terbuka tidak sama dengan ringan, dan gratis diunduh tidak sama dengan gratis dijalankan. Kalau lo mau merasakan model kelas ini tanpa menyewa server, bahasan [model open weight yang lebih masuk akal buat dicoba](/artikel/muse-glimmer-1-5-model-ai-open-weight-gratis-meta/) dan panduan [menjalankan AI gratis di laptop sendiri pakai Ollama](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) jauh lebih dekat ke perangkat lo hari ini.

## Sumber

- [GLM-5.4, model card resmi di Hugging Face](https://huggingface.co/zai-org/GLM-5.4)
- [GLM-5.4, blog resmi Z.ai](https://z.ai/blog/glm-5.4)
- [GLM-5.4 License, berkas resmi di repo](https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE)

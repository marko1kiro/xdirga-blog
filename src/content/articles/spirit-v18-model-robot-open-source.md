---
title: "Spirit v1.8, Otak Robot Open Source yang Makin Hemat Data"
seoTitle: "Spirit v1.8, Otak Robot Open Source yang Makin Hemat Data"
seoDescription: "Spirit AI merilis Spirit v1.8, model robot open source yang cuma butuh 500 jam data buat ngalahin pendahulunya yang dilatih 5.000 jam, ini angka dan cara cobanya."
description: "Spirit AI merilis Spirit v1.8, model robot open source yang cuma butuh 500 jam data buat ngalahin pendahulunya yang dilatih 5.000 jam, ini angka dan cara cobanya."
category: berita
tags: ["spirit v1.8", "robot ai", "open source", "vla", "spirit ai", "model robot"]
author: xdirga
publishedAt: 2026-12-08T17:15:00+07:00
status: published
featured: false
trending: false
cover: /covers/spirit-v18-model-robot-open-source.jpg
coverAlt: "Ilustrasi abstrak jaringan simpul data dan aliran cahaya magenta dan cyan di atas latar teal gelap, tanpa teks dan tanpa karakter"
---

Di sebuah rumah sungguhan, robot Moz1 misahin gelas kertas yang menumpuk rapat, naruh satu gelas di bawah mesin kopi, terus pencet tombolnya sampai kopi selesai diseduh. Adegan lain di rumah yang sama, robot itu buka pintu kulkas, singkirin barang yang menghalangi, ambil sebotol minuman dari ruang yang sempit, lalu nutup pintu kulkasnya pakai tangan satunya sambil tetap megang botol. Semua itu dikerjain satu model yang sama, Spirit v1.8, yang diumumkan Spirit AI hari ini, 8 Desember 2026, dan dirilis open source.

Yang bikin rilis ini menarik bukan cuma robotnya bisa bikin kopi. Selama ini dunia robot belajar dengan cara yang boros. Makin banyak data, makin pintar, begitu rumusnya. Masalahnya, data robot itu mahal. Tiap jam demonstrasi butuh orang, perangkat, dan waktu. Spirit v1.8 justru ngebalik logikanya. Bukan nambah data sebanyak banyaknya, tapi bikin tiap jam data yang ada menghasilkan kemampuan yang lebih besar.

## 500 Jam Lawan 5.000 Jam

Angka paling gampang dicerna dari pengumuman ini ada di perbandingan dengan pendahulunya. Spirit v1.5, model open source Spirit AI sebelumnya yang rilis Januari 2026, dilatih dengan 5.000 jam data. Spirit v1.8 cuma butuh 500 jam data pretraining buat mencapai error prediksi aksi yang lebih rendah dari v1.5. Sepersepuluh datanya, hasil yang lebih bagus.

Di balik angka itu ada kurva scaling yang membaik. Besaran eksponen scaling naik dari 0,0278 di v1.5 jadi 0,0347 di v1.8, naik sekitar 25 persen. Praktisnya, kenaikan data 10 kali lipat di v1.8 memberi penurunan error yang sama dengan kenaikan data sekitar 18 kali lipat di v1.5. Kalau diekstrapolasi, v1.5 butuh sekitar 2,2 juta jam data pretraining buat nyamain error yang dicapai v1.8 dengan 5.000 jam. Jauh banget.

| Ukuran | Spirit v1.5 | Spirit v1.8 |
| --- | --- | --- |
| Data pretraining yang dibandingkan | 5.000 jam | 500 jam |
| Eksponen scaling | 0,0278 | 0,0347 |
| Kenaikan data buat penurunan error yang sama | 18 kali lipat | 10 kali lipat |

Buat lo yang ngikutin dunia model AI open source, pola ini familiar. [Amazon Ergo](/artikel/amazon-ergo-model-ai-open-weights-gratis/) juga dirilis open weights minggu lalu. Bedanya, Ergo main di teks dan gambar, Spirit v1.8 main di dunia fisik, di mana data itu jauh lebih mahal dikumpulin.

## Diuji di Rumah Beneran, Bukan Cuma di Lab

Banyak model robot yang kelihatan hebat di lab, lalu gagap begitu ketemu rumah beneran. Meja putih, cahaya stabil, benda yang itu itu aja, itu kondisi lab. Di rumah, tatanan benda berubah tiap percobaan, cahaya bergeser sepanjang hari, dan tugasnya berantai. Spirit AI nguji v1.8 di kondisi yang kedua.

Uji zero shot, alias tugas yang belum pernah dilihat modelnya, dilakukan di 66 skenario dengan 194 instruksi dan 970 percobaan di robot Moz1. Hasilnya 40,4 persen berhasil. Bandingin sama dua model open source lain yang diuji dengan cara yang sama. Xiaomi Robotics 1 cuma 16,0 persen, π0.5 cuma 12,0 persen. Artinya v1.8 unggul 153 persen secara relatif dari Xiaomi Robotics 1 dan 237 persen dari π0.5.

Uji few shot juga menang telak. Dengan fine tuning memakai 20 demonstrasi per kategori tugas, Spirit v1.8 mencapai 62,2 persen. Xiaomi Robotics 1 di angka 39,2 persen, π0.5 di 27,5 persen.

| Uji di robot Moz1 | Spirit v1.8 | Xiaomi Robotics 1 | π0.5 |
| --- | --- | --- | --- |
| Zero shot, 66 skenario | 40,4 persen | 16,0 persen | 12,0 persen |
| Few shot, 20 demonstrasi per tugas | 62,2 persen | 39,2 persen | 27,5 persen |

Satu model yang sama juga di fine tune bersama buat enam kategori tugas rumah tangga, dengan 100 demonstrasi per tugas. Hasilnya yang lo baca di pembuka tadi, bikin kopi, ambil minuman dari kulkas, bikin salad, beresin meja makan, sampai bersihin sofa pakai lint roller buat ngangkat bulu kucing. Semua dikerjain di rumah sungguhan, bukan set lab.

## Satu Otak Buat Dua Badan Robot

Bagian yang paling gampang diremehin dari rilis ini justru yang paling penting buat masa depan robot. Spirit v1.8 tidak cuma jalan di Moz1, robot buatan Spirit AI sendiri. Model yang sama dipindah ke Franka, lengan robot satu tangan yang bentuknya beda jauh dari Moz1.

Hasilnya, di 24 tugas Franka, Spirit v1.8 mencapai 66,2 persen, unggul 15,2 poin persentase dari model terbaik berikutnya. Di tugas yang benar benar baru buat modelnya, angka keberhasilannya 52,9 persen. Yang bikin ini menarik, data Franka open source cuma kurang dari 1 persen dari seluruh data pretraining v1.8. Jadi model ini tidak hafal Franka, dia beneran mindahin kemampuan fisik yang dipelajari di satu badan robot ke badan robot lain.

Kalau kemampuan kayak gini bisa diandalkan, pengembang robot tidak perlu ngumpulin data dari nol buat tiap model robot baru. Itu kabar bagus buat siapa pun yang lagi bangun robot, dan kabar yang relevan juga buat lo yang ngikutin [robot humanoid buat pabrik](/artikel/ubtech-walker-s3-humanoid-pabrik/), di mana tiap platform robot selama ini belajar sendiri sendiri.

## Kenapa Sedikit Data Bisa Lebih Pintar

Spirit AI sendiri ngejelasin tiga hal yang mereka perbaiki. Yang pertama kualitas data. Mereka bangun uDAS, alat pengumpul data genggam portabel, yang mencapai rata rata error lokalisasi 1 mm, dan error replay trajektori di Moz1 tetap di bawah 2 mm. Ada juga pipeline kontrol kualitas otomatis yang ngecek integritas data, lalu review manual menemukan 95 persen data yang lolos pipeline itu memenuhi standar kualitas mereka.

Yang kedua keragaman data. Spirit v1.8 nggabungin data manipulasi tanpa embodiment dari uDAS, data teleoperasi dari Moz1, dan data dari platform robot lain. Dataset uDAS-nya sendiri mencakup lebih dari 12 kategori scene, lebih dari 100.000 demonstrasi, dan lebih dari 50 skill.

Yang ketiga campuran data latih. Tiga jenis data yang saling melengkapi dilatih bersama, dengan rasio sampling yang dioptimasi pakai umpan balik dari hasil latih. Intinya, data yang menutup kekurangan diberi porsi lebih besar, data yang isinya sudah diulang ulang dikurangi.

Co-founder dan Chief Scientist Spirit AI, Gao Yang, ngomong lugas soal ini. Volume data itu penting, katanya, tapi efisiensi data lebih penting. Pertanyaannya bukan berapa banyak data yang lo punya, tapi berapa kemampuan yang bisa dipakai ulang dari tiap jam data itu.

## Lo Bisa Coba Sendiri

Bobot model dan alat pendukungnya dirilis open source. Ada dua checkpoint di Hugging Face, satu buat Moz1 dan satu lagi yang sudah di fine tune buat Franka. Kode lengkapnya ada di GitHub.

```bash
git clone https://github.com/Spirit-AI-Tech/spirit-v1.8
```

Syarat minimum buat jalaninnya, Python 3.10 ke atas, PyTorch dengan CUDA, dan beberapa paket dengan versi yang sudah ditentukan di halaman modelnya.

```bash
pip install "torch>=2.8,<2.9" transformers==4.57.1 diffusers==0.35.2
```

Model ini dibangun di atas backbone Qwen3-VL-4B-Instruct, dengan action expert Mixture of Transformers yang dilatih pakai flow matching, dan API inferensi PyTorch bernama SpiritExecutor. Buat lo yang biasa mainin model open source di laptop, ini bukan model yang tinggal jalan di CPU. Lo butuh GPU dengan CUDA, sesuai syarat di atas.

Satu hal yang wajib lo catat, angka 40,4 persen itu tetap angka 40,4 persen. Artinya di tugas yang belum pernah dilihat, robot ini masih gagal lebih sering daripada berhasil. Spirit v1.8 bukan robot pembantu yang siap lo beli besok pagi. Ini fondasi penelitian yang dibuka ke publik, supaya pengembang lain bisa ngetes, ngasih umpan balik, dan ngebangun di atasnya. Spirit AI sendiri didirikan 2024 dan fokusnya memang di model embodied general purpose, jadi rilis ini langkah awal, bukan garis finis.

Kalau lo penasaran, mulai dari tech blog resminya di spirit-ai.com, terus lanjut ke repo GitHub-nya. Di sana ada video demo lengkapnya, dari bikin kopi sampai beresin sofa, dan semuanya direkam di rumah sungguhan.

---

**Sumber:** [PR Newswire, Spirit AI Launches Spirit v1.8](https://en.prnasia.com/story/559627-0.shtml) · [Tech Blog resmi Spirit AI, Spirit v1.8](https://www.spirit-ai.com/en/research/spirit-v1-8) · [Hugging Face, Spirit v1.8 Moz1](https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1) · [GitHub, Spirit v1.8](https://github.com/Spirit-AI-Tech/spirit-v1.8) · [Hugging Face, Spirit v1.8 Franka](https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Franka)

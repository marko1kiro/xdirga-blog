---
title: "River-1-Base Dibuka, Model 2,66T dari Tim Empat Orang"
seoTitle: "River-1-Base Dibuka, Model 2,66T dari Tim Empat Orang"
seoDescription: "River-1-Base rilis open weight 2,66 triliun parameter, 52,8 miliar aktif per token. Isi rilis, lisensi, dan kenapa lo belum bisa mengajaknya chat."
description: "River-1-Base rilis open weight 2,66 triliun parameter, 52,8 miliar aktif per token. Isi rilis, lisensi, dan kenapa lo belum bisa mengajaknya chat."
category: berita
tags: ["river-1-base", "model ai open weight", "river ai", "mixture of experts", "hugging face", "model bahasa besar"]
author: xdirga
publishedAt: 2027-01-01T12:36:00+07:00
status: published
featured: false
trending: false
cover: /covers/river-1-base-model-open-weight-2-66t-empat-orang.jpg
coverAlt: "Rak server abstrak bercahaya magenta dan cyan di ruang teal gelap dengan aliran data melengkung tanpa teks dan tanpa karakter"
---
Unduhannya 5,32 TB. Angka itu saja sudah memberi tahu lo ini bukan model yang bisa lo coba iseng di laptop malam ini. Tapi justru di situlah berita River-1-Base jadi menarik, karena bobot lengkapnya dibuka untuk publik pada 31 Desember 2026, bukan dikunci di balik API saja.

Model open weight ini membawa total 2,66 triliun parameter dengan konteks asli 1.048.576 token. Kedengarannya seperti monster yang mustahil dijalankan siapa pun di luar perusahaan raksasa. Cerita di balik pelatihannya malah sebaliknya, timnya cuma empat orang dan proyeknya dikerjakan sekitar 60 hari menurut pengumuman resmi River.

## Empat Orang Enam Puluh Hari

River menyebut tim empat orang itu membangun seluruh proyek dalam waktu kurang lebih 60 hari. Pekerjaannya bukan cuma menjalankan pelatihan. Mereka menulis mesin pelatihan Rust dan CUDA beserta pustaka kolektifnya dari nol, mengkalibrasi aturan penskalaan, menyusun kurikulum data, lalu menjalankan pelatihan penuh di 2.304 GPU NVIDIA GB300.

Total data latihnya 15,42 triliun token. Tahap awalnya 14,05 triliun token pada konteks 16K, dilanjutkan 1,19 triliun token kode panjang dan materi sains pada konteks 262K, lalu ditutup 178 miliar token pada konteks asli 1M. Jadi jendela konteks sejuta token itu bukan tempelan di akhir brosur, melainkan tahap penutup pelatihannya sendiri.

Soal biaya, River mengklaim seluruh pelatihan menghabiskan sekitar 1,38 juta jam GPU GB300. Dengan tarif pasar contoh 5,45 dolar per jam yang mereka pilih sendiri, hitungannya sekitar 7,5 juta dolar. Catat kata contohnya baik baik. Itu perkiraan memakai tarif pilihan pembuat, bukan tagihan yang diaudit pihak luar.

## Yang Bekerja Tiap Token Cuma Sebagian Kecil

Rahasia ukuran raksasanya ada di cara parameternya dipakai. Dari 2,66 triliun parameter, yang aktif untuk tiap token hanya 52,8 miliar. River menyebut rasio itu sparsity 50,4 kali dan mengklaimnya sebagai yang tertinggi di antara model fondasi autoregresif publik. Klaim tertinggi itu datang dari tabel perbandingan mereka sendiri, jadi perlakukan sebagai klaim pembuat sampai ada yang membantahnya dengan data.

Mekanismenya memakai mixture of experts di semua 62 lapisnya. Tiap lapis punya 1.536 pakar yang bisa dipilih router, dan hanya 16 pakar yang menyala untuk satu token, ditambah dua pakar bersama. Bayangkan gudang dengan 1.536 ruangan spesialis, lalu tiap pertanyaan hanya membuka 16 pintu. Kapasitas pengetahuannya besar, tapi ongkos hitung per token tetap jauh lebih kecil daripada ukuran totalnya.

Ada juga memori kondisional bernama Engram di lapis 1 dan 30, totalnya sekitar 235 miliar parameter. Tabel itu dirancang tinggal di memori CPU host dan dialirkan saat dibutuhkan. Buat pembaca yang penasaran pola open weight lain, bandingkan dengan [Ling-3.3-flash open weight 560B berlisensi MIT](/artikel/ling-3-3-flash-open-weight-560b-lisensi-mit/) dan [HY4.1-Flash open weight 220B yang aktif 12B](/artikel/hy4-1-flash-open-weight-220b-aktif-12b/). Skalanya beda jauh, tapi gagasan mengaktifkan sebagian kecil parameter itu sama.

## Hitungan Sendiri Soal Ukuran Unduhannya

Biar kebayang seberapa jauh model ini dari komputer rumahan, gue hitung dari angka resmi model card. Bobotnya tersimpan dalam 254 berkas safetensors berukuran total 5,32 TB. Tabel Engramnya sendiri 469,3 GB dan dirancang duduk di RAM CPU, sedangkan sisa bobot terkemasnya sekitar 1,88 TB di memori GPU yang tersebar ke 16 jalur pakar.

| Hitungan gue dari angka resmi | Hasilnya |
| --- | --- |
| Total parameter dibagi parameter aktif | 2.661,5 miliar dibagi 52,8 miliar sama dengan 50,4 kali |
| Waktu unduh 5,32 TB di koneksi 100 Mbps yang stabil penuh | Sekitar 118 jam atau hampir 5 hari nonstop |
| Waktu unduh yang sama di koneksi 1 Gbps yang stabil penuh | Sekitar 11,8 jam |

Hitungan unduh itu asumsi kecepatan penuh tanpa gangguan, jadi praktiknya hampir pasti lebih lama. Intinya jelas. Open weight di sini berarti bobotnya boleh lo ambil dan pelajari, bukan berarti lo bisa menjalankannya di rumah. Buat pengalaman AI lokal yang beneran masuk akal di laptop, jalur seperti [Ollama buat menjalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) masih jauh lebih waras.

Kode resmi di model card juga menunjukkan cara memuatnya memakai Transformers dengan kode kustom dari repo. Potongan intinya begini.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

repo = "riverai-org/River-1-Base"
tokenizer = AutoTokenizer.from_pretrained(repo, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    repo,
    trust_remote_code=True,
    dtype="auto",
    device_map="auto",
)
```

Model card mengingatkan pengaturan device_map otomatis itu cocok buat konfigurasi uji kecil atau host multi GPU dengan memori gabungan yang cukup. Untuk penyajian penuh, tabel Engramnya harus ditaruh di CPU. Jadi potongan kode di atas adalah pintu masuk resmi, bukan janji bahwa satu kartu grafis rumahan sanggup menampungnya.

## Skornya Bagus di Kertas River Sendiri

River membandingkan model dasarnya melawan DeepSeek-V4-Pro-Base yang dilatih 33 triliun token, memakai harness yang sama dan decoding greedy. Di tabel resmi itu River-1-Base mencatat 59,91 persen di SWE-bench Verified Func melawan 44,40 persen, lalu 82,18 persen di MATH melawan 71,24 persen. Mereka juga memakai set evaluasi privat berisi 2.000 berkas kode open source baru dan makalah arXiv yang terbit sesudah batas data semua model pembanding.

Angka angka itu menarik, tapi semuanya hasil pengujian River sendiri. Belum ada reproduksi independen yang gue temukan saat artikel ini ditulis. Jadi bacanya begini saja, model ini menjanjikan di atas kertas pembuatnya, dan ujian sebenarnya adalah apakah tim luar bisa mengulang hasilnya.

River juga cukup terbuka soal dua kelemahannya. Sebanyak 25,5 persen unit di dua puluh lapis pertama tetap dorman alias tidak ikut bekerja. Lalu fokus anggaran tokennya ke kode, sains, dan dokumen panjang membuat ingatan trivia dan pengetahuan web non Inggrisnya tertinggal. Buat pembaca Indonesia, kelemahan kedua itu bukan catatan kaki. Itu alasan untuk tidak berharap model dasar ini langsung fasih soal konteks lokal.

## Lisensinya Longgar dengan Satu Syarat Nama

Bobot lengkapnya dirilis di Hugging Face di bawah River Open Model License. Isinya mengizinkan pemakaian komersial, riset, fine tuning, reinforcement learning, distilasi, dan redistribusi untuk organisasi ukuran apa pun. Syaratnya satu, model turunan yang didistribusikan wajib tetap membawa nama River.

Satu hal lagi yang wajib lo tahu sebelum berharap lebih. Model cardnya menegaskan River-1-Base adalah checkpoint dasar hasil pretraining, bukan model yang sudah dilatih mengikuti instruksi dan bukan model chat. Prompt yang diharapkan adalah kelanjutan dokumen atau kode mentah. Jadi tidak ada asisten siap ngobrol di dalam unduhan 5,32 TB itu, yang ada adalah fondasi mentah buat tim yang sanggup melatihnya lebih lanjut.

Kalau lo developer atau tim riset, langkah masuk akalnya adalah membaca model card dan teks lisensinya dulu, lalu menilai apakah klaster yang lo punya sanggup menampungnya sebelum mengunduh apa pun. Kalau lo cuma penasaran, pantau saja apakah ada turunan hasil post training yang muncul dan apakah skor klaim River bertahan saat diuji orang lain.

Sumber bacaan lo bisa mulai dari [pengumuman resmi River-1-Base](https://river.ai/river-1-base) dan [model card resminya di Hugging Face](https://huggingface.co/riverai-org/River-1-Base).

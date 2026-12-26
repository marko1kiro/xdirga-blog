---
title: "DeepSeek Search API Kini Bisa Cari Gambar"
seoTitle: "DeepSeek Search API Kini Bisa Cari Gambar"
seoDescription: "DeepSeek menambahkan pencarian gambar ke Search API pada 25 Desember 2026. Dua modenya cari pakai teks atau gambar contoh, tarifnya sama dengan pencarian teks."
description: "DeepSeek menambahkan pencarian gambar ke Search API pada 25 Desember 2026. Dua modenya cari pakai teks atau gambar contoh, tarifnya sama dengan pencarian teks."
category: berita
tags: ["deepseek", "api pencarian", "pencarian gambar", "api ai", "developer"]
author: xdirga
publishedAt: 2026-12-26T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/deepseek-search-api-bisa-cari-gambar.jpg
coverAlt: "Kaca pembesar bercahaya cyan dan magenta melayang di atas ubin gambar digital di latar teal gelap, satu ubin menyala magenta dan terhubung jejak cahaya ke ubin lain, tanpa teks dan tanpa karakter"
---

Lo punya foto produk tapi tidak tahu namanya, atau lo punya kata kunci tapi butuh gambarnya sekalian. Dua kebutuhan itu sekarang bisa lo lempar ke satu API yang sama. DeepSeek mengumumkan lewat catatan perubahan resminya pada 25 Desember 2026 bahwa Search API mereka kini mendukung pencarian gambar, digerakkan mesin pencari buatan DeepSeek sendiri.

Catat dulu batasnya biar tidak salah baca. Ini fitur API buat developer, bukan tombol baru yang otomatis nongol di aplikasi chat DeepSeek buat semua orang. Yang berubah adalah alat yang bisa lo pasang di aplikasi, bot, atau alur kerja lo sendiri. Panduan resminya gue cek langsung pada 26 Desember 2026, dan semua angka di artikel ini datang dari halaman itu.

## Dua Cara Bertanya, Satu Pintu Masuk

Mode pertama namanya `text_to_image`. Lo kirim teks, misalnya nama barang atau deskripsi suasana, lalu hasilnya berisi gambar beserta teks pendampingnya. Mode kedua namanya `image_to_image`. Lo kirim gambar contoh, dan API mencari gambar yang mirip, boleh lo tambahi keterangan teks biar maksud lo lebih sempit. Kalau yang lo pedulikan cuma sebagian gambar, misalnya logo di pojok foto kemasan, lo bisa membatasi area pencariannya pakai koordinat relatif dari gambar contoh itu.

Keduanya masuk lewat pintu yang sama, yaitu `POST https://api.deepseek.com/v1/tools/search`, dengan kunci API DeepSeek yang sama seperti yang lo pakai buat modelnya. Jumlah hasil bisa lo atur dari 1 sampai 50, dan kalau tidak lo atur, bawaannya 10 hasil.

Ini contoh resmi dari panduan DeepSeek buat mode cari gambar pakai teks, gue salin apa adanya.

```bash
curl https://api.deepseek.com/v1/tools/search \
  -H "Authorization: Bearer <DeepSeek API Key>" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "text_to_image",
    "query": "DeepSeek V4 release poster",
    "count": 5
  }'
```

Buat mode gambar contoh, gambarnya bisa lo kirim sebagai tautan atau sebagai base64. Format yang diterima JPEG, PNG, GIF dengan frame pertama saja, dan WebP. Ukuran gambar contoh maksimal 32 MiB, dan tiap sisinya antara 10 sampai 8.192 piksel. Batas itu longgar buat foto HP biasa, jadi lo jarang perlu mengecilkan gambar dulu sebelum mengirimnya.

## Tarifnya Sama, Ini Hitungan Gue

Bagian yang paling gampang disalahpahami adalah harganya, jadi gue hitung pelan pelan dari tarif resminya. Pencarian teks dan pencarian gambar berbagi tarif yang sama, yaitu 0,75 dolar AS per 1.000 request yang berhasil. Request baru ditagih kalau balasannya HTTP 200 dan daftar hasilnya tidak kosong. Request yang gagal, hasilnya kosong, atau gambar contohnya tidak valid tidak ikut ditagih. Jumlah hasil yang lo minta juga tidak mengubah harga per request.

| Pemakaian lo | Perkiraan biaya dari tarif resmi |
| --- | --- |
| 100 request berhasil | 0,075 dolar AS |
| 1.000 request berhasil | 0,75 dolar AS |
| 10.000 request berhasil | 7,5 dolar AS |
| 100.000 request berhasil | 75 dolar AS |

Artinya satu pencarian gambar yang berhasil biayanya kurang dari seperseribu dolar. Buat fitur kecil seperti tombol cari produk serupa di toko online atau alat bantu riset visual buat tim konten, angka itu nyaris tidak terasa. Yang perlu lo jaga justru request yang tidak perlu, karena seribu klik iseng tetap seribu request yang berhasil.

Ada satu pengecualian yang menguntungkan. Pencarian yang dijalankan model lewat alat bawaan di sisi server tidak ditagih terpisah, yang lo bayar hanya token modelnya. Tarif di atas berlaku kalau aplikasi lo memanggil Search API langsung dari klien. Batas lajunya 100 request per detik per akun, dan kuota itu dipakai bersama antara pencarian teks dan gambar. Buat kebanyakan aplikasi kecil, langit langit itu jauh di atas kebutuhan harian lo.

## Jebakan Link Tujuh Hari

Hasil pencarian gambar membawa dua tautan sementara, satu buat gambar aslinya dan satu buat thumbnail. Keduanya bisa langsung lo tampilkan, misalnya di tag gambar halaman web, tanpa kunci API dan tanpa biaya tambahan. Kedengarannya enak sampai lo baca kalimat berikutnya di panduan resmi. Tautan itu kedaluwarsa setelah 7 hari, dan tautan yang sudah kedaluwarsa membalas HTTP 410. Cara memperbaruinya adalah menjalankan pencarian lagi.

Jadi jangan simpan tautan mentah itu ke database seolah olah dia alamat permanen. Kalau gambar hasil pencarian mau lo tampilkan berminggu minggu, unduh berkasnya dan simpan di tempat lo sendiri, tentu sambil menghormati hak pakai gambar aslinya. Soal hak pakai ini pernah gue bahas lebih panjang di [gambar AI gratis dan lisensinya](/artikel/gambar-ai-gratis-boleh-dipakai-jualan-cek-lisensi/), dan logika kehati hatiannya berlaku juga buat gambar hasil pencarian. Kalau lo lebih sering berurusan dengan model yang jalan lokal, bandingkan rasanya dengan [menjalankan AI gratis di laptop sendiri pakai Ollama](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/). Di sana tidak ada tarif per request, tapi juga tidak ada indeks gambar web yang siap lo tanya. Buat daftar API model gratis lain yang pernah gue kumpulkan, lo bisa mampir ke [7 API LLM gratis tanpa tanggal berakhir](/artikel/7-api-llm-gratis-tanpa-tanggal-berakhir/).

## Layak Lo Coba Buat Apa

Menurut gue, nilai berita ini bukan di kata pencariannya, melainkan di kesederhanaannya. Satu kunci, satu endpoint, dua mode, satu tarif. Developer kecil yang kemarin harus menggabungkan layanan pencarian teks dan layanan pencarian gambar yang berbeda sekarang punya pilihan yang lebih ringkas buat dicoba. Gue belum menguji kualitas hasilnya dengan kunci API sendiri, jadi gue tidak akan mengklaim hasil pencariannya lebih bagus atau lebih jelek dari layanan lain. Yang bisa gue pastikan dari dokumen resminya adalah cara memanggilnya, batasnya, dan biayanya.

Kalau lo mau mencobanya, mulai dari mode teks dulu dengan lima hasil, lihat bentuk balasannya, lalu baru naik ke mode gambar contoh. Simpan gambar yang benar benar lo butuhkan, jangan simpan tautannya. Tujuh hari itu cepat sekali lewat kalau lo lupa.

## Sumber

- Catatan perubahan resmi DeepSeek API, 25 Desember 2026. https://api-docs.deepseek.com/updates/
- Panduan resmi Web Search DeepSeek, bagian Image Search dan Billing. https://api-docs.deepseek.com/guides/search/

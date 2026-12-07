---
title: "GPU Google Colab Gratis, Coba AI Berat Tanpa Laptop Baru"
seoTitle: "GPU Google Colab Gratis, Coba AI Berat Tanpa Laptop Baru"
seoDescription: "GPU gratis Google Colab buat latihan AI dan fine tuning lewat browser. Ini cara mulai dari nol, batas tier gratisnya, dan kapan lo perlu bayar."
description: "GPU gratis Google Colab buat latihan AI dan fine tuning lewat browser. Ini cara mulai dari nol, batas tier gratisnya, dan kapan lo perlu bayar."
category: teknologi
tags: ["google colab", "gpu gratis", "ai gratis", "machine learning", "jupyter notebook", "fine tuning"]
author: xdirga
publishedAt: 2026-12-07T12:35:00+07:00
status: published
featured: false
trending: false
cover: /covers/coba-ai-berat-gratis-pakai-gpu-google-colab.jpg
coverAlt: "Ilustrasi laptop dengan jendela notebook dan kartu grafis bergaya abstrak warna magenta dan cyan di atas latar terang, tanpa teks dan tanpa karakter"
---

Kipas laptop lo bunyi kayak mau lepas landas tiap kali lo coba jalanin model AI yang agak gede. RAM penuh, prosesnya merangkak, terus mati di tengah jalan. Kalau itu yang lo alamin, lo nggak sendirian. Dan kabar baiknya, lo nggak harus beli laptop baru buat nyobain AI yang berat.

Google Colab itu Jupyter Notebook yang jalan di browser dan kasih akses gratis ke GPU dan TPU. Lo nggak perlu instal apa pun. Yang lo butuh cuma akun Google dan koneksi internet. Artikel ini ngebawa lo dari nol sampai notebook pertama lo jalan di GPU, plus batas batas yang wajib lo tahu supaya nggak kecewa di tengah jalan.

## Colab Itu Apa dan Kenapa Gratis

Colab adalah layanan Jupyter Notebook yang dihosting Google dan tidak butuh setup apa pun. Lo buka di browser, langsung bisa nulis dan jalanin kode Python. Google sendiri bilang Colab kasih akses gratis ke sumber daya komputasi, termasuk GPU dan TPU, dan Colab memang dirancang buat machine learning, data science, dan pendidikan.

Yang gratis di sini beneran gratis. FAQ resmi Google jawab pertanyaan itu dengan satu kata, ya. Tapi ada catatan penting yang sering kelewat. Sumber daya gratis tidak dijamin dan tidak tanpa batas, dan limitnya bisa berubah ubah. Google bahkan tidak memublikasikan angka limitnya, salah satunya karena angkanya bisa berubah seiring waktu. Jadi kalau suatu hari lo dapat GPU dan besoknya tidak, itu bukan error. Itu memang cara kerja tier gratis.

Colab fokus ke Python dan ekosistem tools di sekitarnya. Python 2 sudah tidak didukung lagi, jadi semua contoh di artikel ini pakai Python 3. Notebook lo tersimpan di Google Drive dan bisa dibagikan kayak Google Docs atau Sheets. Lo juga bisa muat notebook dari GitHub kalau kodenya sudah ada di sana.

Colab sekarang juga punya sisi AI First. Ada Gemini di dalam notebook dan Data Science Agent yang bisa menganalisis data, bikin rencana, jalanin kode, dan nunjukin hasilnya sendiri. Buat pakai fitur AI di Colab, umur akun Google lo harus 18 tahun ke atas.

## Notebook Pertama Lo, dari Nol sampai Jalan

Caranya pendek. Buka colab.research.google.com dan login pakai akun Google lo. Klik notebook baru. Sebelum nulis kode apa pun, nyalain dulu GPU nya. Buka menu Runtime, pilih Change Runtime Type, lalu atur Hardware Accelerator ke GPU. Kalau lo mau coba TPU, pilih TPU di menu yang sama.

Notebook baru lo otomatis tersimpan di Drive, jadi lo tidak perlu pencet simpan tiap lima menit. Tapi ada satu kebiasaan yang sebaiknya lo bangun dari awal. Kasih nama notebook lo dengan jelas sebelum isinya numpuk. Notebook tanpa nama itu gampang hilang di antara file Drive yang lain.

## Bukti GPU Lo Beneran Nyala

Jangan percaya menunya doang. Cek sendiri GPU lo dengan dua sel ini. Sel pertama nampilin info kartu grafisnya.

```bash
!nvidia-smi
```

Sel kedua ngecek dari Python apakah PyTorch bisa lihat GPU itu.

```python
import torch

print(torch.cuda.is_available())
print(torch.cuda.get_device_name(0))
```

Kalau dua duanya keluar dengan benar, berarti GPU lo sudah siap dipakai. Buat ngetes beneran, jalanin satu sel kecil yang ngitung di GPU.

```python
import torch

x = torch.randn(1000, 1000, device="cuda")
print((x @ x.T).mean())
```

Sel itu bikin tensor acak di GPU, ngitung perkalian matriks, lalu nampilin rata ratanya. Kalau sel ini jalan tanpa error, lo sudah resmi lari di atas GPU, bukan di CPU laptop lo.

## Buat Apa Aja GPU Gratisan Ini

GPU gratisan ini paling pas buat empat hal. Latihan machine learning, fine tuning model kecil, jalanin model yang berat buat laptop lo, dan analisis data yang butuh komputasi lumayan. Buat keempat hal itu, Colab jauh lebih murah daripada beli laptop baru, karena harganya nol.

Buat milih model yang mau lo jalanin, artikel [Memilih Model AI Gratis, Mana yang Masih Layak Dipakai](/artikel/memilih-model-ai-gratis/) bisa jadi titik mulai. Dan kalau lo main sama model yang konteksnya panjang, ada baiknya lo paham dulu kenapa chat AI bisa tiba tiba lupa, yang dibahas di [Token dan Context Window, Kenapa Chat AI Tiba Tiba Lupa](/artikel/token-context-window-kenapa-chat-ai-tiba-tiba-lupa/).

Kalau laptop lo sendiri sudah cukup buat kerjaan ringan, Colab tetap berguna buat kerjaan yang sesekali butuh otot lebih. Dan kalau lo lebih suka jalanin AI di laptop sendiri tanpa internet, [Ollama, Jalankan AI Gratis di Laptop Lo Tanpa API Key](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) adalah jalur lokalnya.

## Batas Tier Gratis yang Wajib Lo Tahu Sebelum Kecewa

Ini bagian yang paling sering bikin orang kecewa, jadi baca pelan pelan. Notebook gratis maksimal jalan 12 jam, tergantung ketersediaan dan pola pemakaian lo. Runtime juga mati kalau lo idle. Kode lo jalan di virtual machine yang sifatnya privat buat akun lo, dan virtual machine itu dihapus kalau sudah idle cukup lama. Colab juga memprioritaskan komputasi interaktif, jadi runtime yang nganggur bakal kehabisan waktu.

Jenis GPU dan TPU yang tersedia berubah ubah seiring waktu. Google tidak memublikasikan jenisnya, dan alasannya jelas, supaya mereka tetap bisa kasih akses gratis. Artinya, GPU yang lo dapat hari ini belum tentu sama dengan yang lo dapat minggu depan. Jangan bangun rencana yang bergantung ke satu jenis GPU tertentu.

Ada juga daftar larangan yang jelas. File hosting, media serving, atau layanan web lain yang tidak ada hubungannya sama komputasi interaktif dilarang. Download torrent dan peer to peer file sharing dilarang. Mining cryptocurrency dilarang. Bikin deepfake dilarang. Remote control kayak SSH shell dan remote desktop dilarang. Dan pakai banyak akun buat ngakalin batas pemakaian juga dilarang.

## Kalau Gratisan Udah Nggak Cukup

Buat yang latihan rutin dan mulai sering kepentok batas gratis, ada paket berbayar. Harganya dalam dolar AS, dan harga rupiah tampil di halaman signup Google saat lo daftar.

| Paket | Harga | Unit compute | Cocok buat |
| --- | --- | --- | --- |
| Gratis | $0 | Tanpa unit | Nyobain dan belajar sesekali |
| Pro | $9.99 per bulan | 100 unit | Yang latihan rutin tiap minggu |
| Pro+ | $49.99 per bulan | 600 unit | Yang butuh sesi panjang sampai 24 jam |
| Pay As You Go | $9.99 per 100 unit | Beli seperlunya | Yang cuma butuh tambahan unit sesekali |

Unit compute itu mata uang bayarnya. Unit yang lo dapat kedaluwarsa 90 hari setelah lo dapat, dan kalau saldo lo habis, lo balik lagi ke batas tier gratis sampai saldo lo nambah. Jadi unit itu bukan langganan yang numpuk selamanya.

Kalau lo langganan paket Google AI yang memenuhi syarat, lo juga dapat benefit Colab premium yang mirip paket berbayar Colab, termasuk jatah unit bulanan, akses ke GPU dan TPU yang lebih kuat, dan di paket yang lebih tinggi ada kemampuan tambahan kayak background execution.

Patokan sederhananya begini. Selama tier gratis masih cukup buat latihan lo, jangan bayar. Bayar pas lo sudah tahu persis batas mana yang bikin kerja lo berhenti, dan unit yang lo beli memang nutupin batas itu.

## Checklist Sesi Pertama Lo

Sebelum lo tutup laptop, cek daftar ini. Kalau semuanya kecentang, sesi pertama lo sudah bener.

- [ ] Notebook baru sudah dibuat dan GPU sudah dipilih di Runtime
- [ ] Sel `!nvidia-smi` sudah jalan dan nampilin kartu grafis
- [ ] Sel `torch.cuda.is_available()` sudah jawab True
- [ ] Satu sel hitung di GPU sudah jalan tanpa error
- [ ] Notebook sudah kesimpan di Drive dengan nama yang jelas
- [ ] Lo sudah tahu batas 12 jam dan larangan yang berlaku

## Mulai dari Satu Sel, Bukan dari Laptop Baru

Colab bukan pengganti laptop yang bagus. Colab itu jalan pintas buat nyobain AI berat tanpa keluar uang dulu. Lo bisa latihan, gagal, coba lagi, dan belajar cara kerja GPU, semuanya dari browser. Kalau nanti kerja lo sudah rutin dan batas gratis mulai menghambat, barulah hitung hitung paket berbayarnya dengan angka yang sudah ada di atas. Buat sekarang, buka colab.research.google.com, bikin notebook baru, dan jalanin sel pertama lo. Lima menit dari sekarang, lo sudah tahu rasanya lari di atas GPU.

## Sumber

- [Google, Colab FAQ](https://research.google.com/colaboratory/faq.html)
- [Fastero, Google Colab Pro](https://fastero.com/blog/google-colab-pro)
- [MacroStack, Alternative to Google Colab](https://www.macrostack.net/alternative-to-google-colab)
- [Flavio Copes, Google Colab](https://flaviocopes.com/google-colab/)
- [Fastero, Colab Compute Units](https://fastero.com/blog/colab-compute-units)

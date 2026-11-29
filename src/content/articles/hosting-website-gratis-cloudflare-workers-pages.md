---
title: "Hosting Website Gratis Selamanya Pakai Cloudflare Workers dan Pages"
seoTitle: "Hosting Website Gratis Selamanya Pakai Cloudflare Workers dan Pages"
seoDescription: "Cloudflare Workers dan Pages bisa menampung website kecil lo tanpa bayar. Jatah gratisnya 100.000 request per hari dan aset statis tanpa batas, paket berbayarnya mulai 5 dolar per bulan."
description: "Cloudflare Workers dan Pages bisa menampung website kecil lo tanpa bayar. Jatah gratisnya 100.000 request per hari dan aset statis tanpa batas, paket berbayarnya mulai 5 dolar per bulan."
category: teknologi
tags: ["cloudflare", "workers", "pages", "hosting gratis", "website"]
author: xdirga
publishedAt: 2026-11-29T07:00:00+07:00
status: published
featured: false
trending: false
cover: /covers/hosting-website-gratis-cloudflare-workers-pages.jpg
coverAlt: "Ilustrasi server dan jaringan global bergaya abstrak dengan kubus bercahaya magenta dan cyan di atas latar gelap, tanpa teks dan tanpa karakter"
---

Temen gue pernah nanya, website portofolio dia yang cuma lima halaman itu harus ditaruh di mana biar online terus tapi tidak makan biaya bulanan. Dia sudah sempat sewa VPS kecil, lalu sadar tagihannya jalan terus padahal pengunjungnya cuma belasan orang sehari. Pertanyaan yang sama muncul di kepala banyak orang yang baru belajar bikin website. Masa iya situs sekecil itu butuh server yang dibayar tiap bulan.

Jawabannya, tidak selalu. Cloudflare punya dua alat yang jatah gratisnya ditulis jelas di dokumentasi resmi. Pages buat situs yang isinya file statis, Workers buat logika yang jalan di server. Dua duanya bisa dipakai tanpa kartu kredit dan tanpa biaya bulanan, selama pemakaian lo masih di dalam angka yang mereka tulis. Artikel ini ngebahas angka itu satu per satu, terus nunjukin cara nyobanya langsung dari laptop lo.

## Dua Alat Buat Dua Kerjaan yang Beda

Pages itu rumah buat file statis. Lo upload HTML, CSS, JavaScript, dan gambar, lalu Pages menyebarkannya ke jaringan Cloudflare di seluruh dunia. Pengunjung buka situs lo, file dikirim dari server terdekat. Tidak ada kode yang jalan di server tiap ada yang buka halaman. Buat landing page, portofolio, blog statis, atau dokumentasi, ini sudah cukup.

Workers itu kebalikannya. Lo nulis kode JavaScript yang jalan di server Cloudflare setiap ada request masuk. Kode itu bisa membalas dengan teks, memanggil API lain, membaca database kecil, atau mengubah respons sebelum sampai ke pengunjung. Buat form kontak, API sederhana, redirect pintar, atau aplikasi kecil yang butuh logika, Workers yang kerja.

Bedanya penting karena jatah gratisnya dihitung dengan cara yang beda. Request ke file statis di Pages tidak dihitung sama sekali. Request yang memanggil kode Worker dihitung ke jatah harian. Jadi situs portofolio yang murni statis praktis tidak pernah menyentuh batas, sementara aplikasi yang tiap kliknya memanggil Worker harus dihitung.

## Angka Gratisnya, Tanpa Basa Basi

Dokumentasi Cloudflare menulis angka paket gratis Workers seperti ini. Request 100.000 per hari. CPU time 10 milidetik per pemanggilan. Memori 128 MB per isolate. Subrequest 50 per request. Jumlah Worker maksimal 100 per akun. Cron Trigger maksimal 5 per akun. File aset statis maksimal 20.000 per versi Worker, tiap file maksimal 25 MiB.

Angka 100.000 request per hari itu reset tiap tengah malam UTC. Kalau lewat, Cloudflare mengembalikan Error 1027 sampai jatah besok dibuka lagi. Buat gambaran, situs yang dikunjungi 1.000 orang sehari dan tiap orang membuka 10 halaman masih di angka 10.000 request. Masih jauh dari batas.

CPU time 10 milidetik kedengarannya kecil, tapi rata rata Worker cuma memakai sekitar 2,2 milidetik per request menurut dokumentasi yang sama. Beban yang lebih berat seperti login, render di sisi server, atau parsing payload besar biasanya memakai 10 sampai 20 milidetik. Jadi selama kode lo ringan, batas ini jarang jadi masalah. Waktu tunggu jaringan seperti memanggil API lain tidak dihitung ke CPU time.

Di luar Workers, ada jatah gratis lain yang ikut kebawa. Workers KV buat simpan data kecil memberi 100.000 kunci dibaca per hari, 1.000 kunci ditulis per hari, dan penyimpanan 1 GB. D1, database SQL-nya Cloudflare, memberi 5 juta baris dibaca per hari, 100.000 baris ditulis per hari, penyimpanan 5 GB, dan 10 database. Log pemakaian dicatat 200.000 event per hari dan disimpan 3 hari. Semua batas harian KV reset tiap pukul 00.00 UTC.

Pages punya angka sendiri. Build gratis 500 kali per bulan, satu build dalam satu waktu, dan tiap build dibatasi 20 menit. Satu situs boleh berisi 20.000 file di paket gratis, tiap file maksimal 25 MiB. Satu proyek boleh punya 100 domain kustom, dan satu akun boleh punya 100 proyek Pages. Deployment disimpan 30 hari, dan 100 deployment terbaru selalu disimpan plus deployment produksi yang sedang jalan.

Yang paling enak, request ke aset statis di Pages gratis dan tidak terbatas di paket gratis maupun berbayar. Dokumentasi Pages menulisnya persis begitu. Request dianggap statis kalau tidak memanggil Functions. Begitu lo menambahkan Functions ke proyek Pages, request itu dihitung ke kuota Workers. Jadi 50.000 request Functions ditambah 50.000 request Workers sudah memakai penuh jatah 100.000 harian lo.

Satu hal lagi yang sering dilupakan orang. Tidak ada biaya transfer data keluar di Workers. Dokumentasi harga menulis tidak ada biaya tambahan untuk transfer data atau throughput. Jadi situs lo yang tiba tiba ramai karena dishare di grup tidak langsung berubah jadi tagihan bandwidth yang menyeramkan. Yang habis duluan biasanya jatah request, bukan bandwidth.

## Coba Langsung, 10 Menit dari Nol

Teori tanpa coba langsung itu gampang dilupakan. Cara tercepat nyoba Workers adalah lewat Wrangler, alat baris perintah resmi Cloudflare. Lo butuh akun Cloudflare dan Node.js terpasang di laptop. Setelah itu satu perintah bikin proyek baru.

```bash
npm create cloudflare@latest -- my-first-worker
```

Pas ditanya, pilih contoh Hello World dan Worker only. Perintah ini membuat folder proyek berisi file konfigurasi Wrangler dan file `src/index.js` yang isinya kode paling minimal. Isi file itu persis seperti yang ditulis di panduan resmi Cloudflare.

```js
export default {
	async fetch(request, env, ctx) {
		return new Response("Hello World!");
	},
};
```

Kode itu cuma membalas tiap request dengan teks Hello World. Tidak ada database, tidak ada routing, tidak ada yang disembunyikan. Buat nyoba di laptop, jalankan perintah berikut lalu buka alamat lokal yang muncul di terminal.

```bash
npx wrangler dev
# buka http://localhost:8787
```

Kalau teksnya muncul, Worker lo sudah jalan. Buat naik ke internet, jalankan `npx wrangler deploy`, dan Worker lo bisa dibuka di alamat `<nama-worker>.<subdomain-lo>.workers.dev`.

File konfigurasinya juga sederhana. Tiga kunci wajib di Wrangler adalah nama Worker, path ke file utama, dan tanggal kompatibilitas yang menentukan versi runtime yang dipakai. Bentuk minimalnya seperti ini.

```toml
name = "my-first-worker"
main = "src/index.js"
compatibility_date = "2026-11-29"
```

Tiga baris itu sudah cukup buat deploy Worker pertama lo. Nanti kalau butuh database atau KV, tinggal tambah binding di file yang sama.

Buat Pages, jalannya lebih gampang lagi. Lo bisa hubungkan repositori Git ke proyek Pages, dan tiap push langsung memicu build dan deploy otomatis. Atau lo bisa upload folder hasil build langsung dari dashboard. Tidak ada kode server yang perlu ditulis kalau situs lo memang statis.

## Tiga Tanda Lo Sudah Waktunya Bayar 5 Dolar

Paket berbayar Workers, yang bernama Workers Paid, tagihan minimumnya 5 dolar AS per bulan per akun. Dengan 5 dolar itu lo dapat 10 juta request per bulan sudah termasuk, plus 0,30 dolar per satu juta request tambahan. CPU time yang termasuk 30 juta milidetik per bulan, plus 0,02 dolar per satu juta milidetik tambahan. Durasi request tidak lagi dibatasi seperti di paket gratis, dan batas CPU per pemanggilan naik dari 10 milidetik jadi 5 menit.

Kapan angka itu masuk akal. Tanda pertama, request harian lo konsisten di atas 100.000. Itu berarti situs lo dikunjungi puluhan ribu orang sehari, dan di titik itu 5 dolar sebulan adalah harga yang wajar. Tanda kedua, kode lo butuh CPU lebih dari 10 milidetik per request secara rutin, misalnya render halaman berat atau proses data yang lumayan. Tanda ketiga, lo butuh fitur yang cuma ada di paket berbayar, seperti Cron Trigger lebih dari 5, Worker lebih dari 100, atau retensi log 7 hari.

Dokumentasi Cloudflare memberi contoh hitung yang gampang diikuti. Worker yang melayani 15 juta request per bulan dengan rata rata 7 milidetik CPU per request menghabiskan 5 dolar langganan, 1,50 dolar buat request tambahan, dan 1,50 dolar buat CPU tambahan. Totalnya 8 dolar sebulan. Situs statis yang tidak memanggil Worker sama sekali tetap 5 dolar, karena request aset statis tidak dihitung. Jadi sebelum upgrade, cek dulu bagian mana yang sebenarnya menghabiskan jatah lo. Kadang yang boros itu bukan pengunjungnya, tapi kode yang memanggil Worker buat hal yang sebenarnya bisa dilayani sebagai file statis.

## Satu Pengaman Biar Tagihan Tidak Lari

Rasa takut terbesar orang soal layanan bayar pakai adalah tagihan yang tiba tiba membengkak karena traffic aneh. Cloudflare menyediakan spending limit, batas pengeluaran yang memblokir pemanggilan baru begitu ambang yang lo tentukan tercapai. Batas ini menghitung biaya request dan CPU setelah jatah termasuk, tidak termasuk biaya langganan 5 dolar, dan bisa menghentikan semua Worker di akun lo. Nyalakan ini sebelum traffic lo naik, bukan sesudah.

Buat yang masih di paket gratis, pengamannya lebih sederhana. Jatah harian habis berarti situs lo mengembalikan Error 1027 sampai tengah malam UTC. Itu memang tidak enak buat pengunjung, tapi setidaknya tidak ada tagihan yang muncul. Kalau situs lo mendadak viral dan jatah habis di tengah hari, itu justru sinyal bagus. Artinya sudah waktunya upgrade, dan lo sudah punya bukti traffic yang nyata buat membenarkan 5 dolar itu.

## Taruh Satu Halaman Online Hari Ini

Lo tidak perlu rencana besar buat mulai. Bikin satu Worker Hello World, deploy, lalu buka alamatnya di HP lo. Rasanya beda ketika kode yang lo tulis di laptop pagi ini sudah bisa dibuka orang lain dari internet sore ini. Setelah itu baru pikirkan langkah berikutnya.

Kalau situs lo statis, pindahkan ke Pages dan biarkan asetnya dilayani gratis tanpa batas. Kalau butuh satu API kecil, tulis Worker yang membalas JSON sederhana, dan perhatikan dashboard pemakaian selama seminggu. Angka di dashboard itu yang akan jawab apakah paket gratis cukup buat lo, atau 5 dolar sebulan sudah waktunya dibayar. Buat yang suka mengotomatiskan kerjaan repetitif, pola yang sama kepakai juga di [otomatisasi tugas tanpa coding pakai Zapier](/artikel/otomatisasi-tugas-berulang-tanpa-coding-zapier-gratis/), bedanya di sana yang jalan adalah alur antar aplikasi, bukan kode lo sendiri. Dan kalau lo lebih suka semua jalan di laptop sendiri tanpa server sama sekali, [Ollama buat jalanin AI gratis di laptop](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) itu jalur yang searah.

## Sumber

- [Cloudflare Workers Pricing](https://developers.cloudflare.com/workers/platform/pricing/)
- [Cloudflare Workers Limits](https://developers.cloudflare.com/workers/platform/limits/)
- [Cloudflare Pages Limits](https://developers.cloudflare.com/pages/platform/limits/)
- [Cloudflare Pages Functions Pricing](https://developers.cloudflare.com/pages/functions/pricing/)
- [Cloudflare Workers Get Started Guide](https://developers.cloudflare.com/workers/get-started/guide/)
- [Wrangler Configuration](https://developers.cloudflare.com/workers/wrangler/configuration/)

---
title: "Server MCP Git Bocorkan Token Lewat Pesan Error"
seoTitle: "Server MCP Git Bocorkan Token Lewat Pesan Error"
seoDescription: "Server MCP Git versi lama bisa membocorkan token dari URL remote lewat pesan error ke model AI. Rilis v2.10.0 memperbaikinya, ini cara cek dan upgrade lo."
description: "Server MCP Git versi lama bisa membocorkan token dari URL remote lewat pesan error ke model AI. Rilis v2.10.0 memperbaikinya, ini cara cek dan upgrade lo."
category: berita
tags: ["mcp", "mcp-server-git", "keamanan ai", "ai agent", "token bocor"]
author: xdirga
publishedAt: 2026-12-27T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/mcp-server-git-bocorkan-token-lewat-pesan-error.jpg
coverAlt: "Ilustrasi abstrak gerbang server teal gelap dengan aliran cahaya magenta yang bocor keluar dari celah panel dan garis cyan yang menutupnya, tanpa teks dan tanpa karakter"
---

Pesan error itu biasanya bagian paling membosankan dari kerja bareng agent AI. Lo baca sekilas, lo perbaiki perintahnya, lalu lo lanjut. Justru di bagian membosankan itulah lubangnya bersembunyi kali ini. Server MCP Git versi lama bisa meneruskan pesan error Git apa adanya ke model, dan kalau URL remote repo lo membawa token, token itu ikut terkirim ke konteks model.

Proyek Model Context Protocol merilis v2.10.0 pada 25 Desember 2026 malam UTC. Catatan rilis resminya lugas saja, rilis ini memperbaiki satu kerentanan di `mcp-server-git` dan lo diminta upgrade ke versi 2026.12.25. Versi yang terdampak adalah semua versi sampai 2026.12.18. Kalau lo memasang server MCP buat agent lo sendiri, misalnya buat [automasi n8n yang lo host sendiri](/artikel/n8n-self-hosted-automasi-kerja-gratis-tanpa-batas-eksekusi/), kabar ini langsung menyentuh dapur lo.

## Pintu Depan Dikunci, Pintu Error Terbuka

Bagian yang bikin gue geleng geleng adalah letak celahnya. Tool `git_remote` sebenarnya sudah menyensor URL yang dia kembalikan, jadi alamat remote yang lo minta lewat tool itu tampil bersih. Masalahnya, jalur error tidak lewat saringan yang sama. Advisory resmi GHSA-wmqp-mjqx-wrvr menyebut dua jalur bernama `_git_stderr()` dan `reported_to_model()` mengembalikan string error Git dan GitPython mentah ke pemanggil tool, tanpa melewati fungsi penyensor `redact_url()`.

Skenarionya begini. Repo lo adalah partial clone, artinya sebagian objek belum diunduh dan baru diambil saat dibutuhkan. Lalu sebuah tool seperti `git_diff` atau `git_show` memicu pengambilan susulan itu, dan pengambilannya gagal, entah karena ditolak 401 atau koneksi ditolak. Pesan kegagalan dari Git bisa mengutip URL remote lo persis seperti tertulis di konfigurasi. Kalau token lo menempel di URL itu, tokennya sekarang duduk di konteks model dan di transkrip percakapan lo.

Ini nyambung dengan obrolan soal [konteks AI yang bisa ikut pindah antar agent](/artikel/interoperable-context-openai-nvidia-microsoft-notion/) yang pernah gue tulis. Konteks yang berpindah itu berguna, tapi apa pun yang masuk ke konteks harus lo anggap sudah dibaca banyak pihak. Token yang nyangkut di sana bukan lagi rahasia.

## Tiga Bentuk URL yang Bocor, Satu yang Aman

Advisorynya menyertakan hasil uji yang rapi, dan gue susun ulang jadi tabel biar lo bisa langsung mencocokkan bentuk URL remote lo sendiri.

| Bentuk URL remote | Hasil uji advisory |
| --- | --- |
| Token jadi username, contohnya `https://TOKEN@host/repo.git` | Bocor |
| Token di query, contohnya `?private_token=TOKEN` | Bocor |
| Token di fragment sesudah tanda pagar | Bocor |
| Pasangan user dan password biasa | Tidak bocor, Git menyensornya sendiri |

Perhatikan baris terakhir. Format yang paling umum justru aman karena Git sudah menutupinya sejak lama. Yang bocor adalah format yang sering dipakai orang buat token akses pribadi, karena token memang sering ditempel sebagai username atau diselipkan di query. Rewrite `insteadof` di konfigurasi Git juga bisa menghasilkan bentuk URL yang sama, jadi sumber tokennya tidak harus tertulis terang terangan di alamat remote.

Soal tingkat bahaya, advisory memberi skor lokal CVSS 4.0 sebesar 8.2 alias High untuk deployment Streamable HTTP tanpa autentikasi yang memang lo nyalakan sendiri. Mereka juga jujur bilang pemelihara boleh menilainya Medium atau High, karena syarat pemicunya berlapis. Harus partial clone, pengambilan susulannya harus gagal, dan tokennya harus menempel di URL. Kelemahannya tercatat sebagai CWE-200, paparan informasi sensitif ke pihak yang tidak berhak.

## Jebakan Upgrade yang Diam Diam Gagal

Di sinilah bagian paling liciknya, dan ini bukan soal lubangnya, melainkan soal perbaikannya. Versi baru `mcp-server-git` dan `mcp-server-time` sekarang butuh Python 3.11 atau lebih baru, karena SDK Python MCP 2.4 tidak lagi mendukung versi di bawahnya. Kalau mesin atau kontainer lo masih Python 3.10, perintah upgrade lo akan selesai tanpa error, tapi pip diam diam tetap memasang versi lama yang belum punya perbaikan ini. Lo merasa sudah aman, padahal belum.

Jadi jangan percaya perintah upgrade yang mulus. Cek dulu versi Python lo, lalu cek versi paket yang benar benar terpasang sesudah upgrade.

```bash
python3 --version
pip install --upgrade mcp-server-git
pip show mcp-server-git
```

Angka yang lo cari di baris versi adalah 2026.12.25. Kalau yang tampil masih 2026.12.18, lo masih di versi rentan. Catatan rilisnya memberi dua jalan keluar, upgrade Python lo, atau jalankan servernya lewat `uvx` yang bisa mengambil Python yang cocok sendiri. Kebiasaan memeriksa ulang kayak gini sama pentingnya dengan [mengamankan akun lo pakai password manager dan passkey](/artikel/password-manager-gratis-hp-passkey-2fa-30-menit/), karena yang berbahaya bukan cuma serangan, tapi rasa aman palsu.

Sesudah perbaikan, semua pesan error disensor dengan cara yang sama seperti keluaran `git_remote`. Ada harga kecilnya. Sisa pesan sesudah URL yang berquery atau berfragment ikut ditahan, jadi sebagian error tidak lagi menampilkan alasan asli dari Git. Buat gue itu tukar tambah yang masuk akal. Pesan error yang sedikit lebih pelit jauh lebih baik daripada token yang jalan jalan.

## Rilis yang Sama Bawa Perbaikan Lain

v2.10.0 bukan cuma soal satu lubang ini. `server-filesystem` naik ke 2.6.0 dan sekarang membatasi pembacaan file teks utuh di 4 MiB, menolak memindahkan file yang sumbernya symlink, dan berhenti menggandakan indentasi saat `edit_file` mencampur tab dan spasi. `server-everything` 2.5.1 mengikat sesi HTTP era 2025 ke principal yang menginisialisasinya. `mcp-server-fetch` dan `mcp-server-time` ikut naik ke 2026.12.25, sementara `server-memory` dan `server-sequential-thinking` tidak berubah.

Di `mcp-server-git` sendiri ada tiga perbaikan perilaku. `git_checkout` tidak lagi menafsirkan nama branch sebagai path file. `git_reset` mengakhiri merge, cherry pick, atau revert yang sedang menggantung. `git_create_branch` menolak nama branch yang memang ditolak Git. Kecil kecil, tapi ini jenis perbaikan yang bikin agent lo berhenti tersandung hal sepele.

Langkah lo sore ini cukup tiga dan semuanya konkret. Cek versi `mcp-server-git` yang terpasang dan pastikan 2026.12.25. Periksa URL remote repo yang pernah lo sentuh pakai agent, terutama yang partial clone. Kalau ada token yang pernah menempel di username, query, atau fragment URL itu, anggap tokennya sudah pernah terlihat model dan putar ganti dengan yang baru. Upgrade menutup lubangnya, rotasi membersihkan jejaknya.

## Sumber

- [Catatan rilis resmi v2.10.0 di GitHub](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0)
- [Advisory resmi GHSA-wmqp-mjqx-wrvr di GitHub](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-wmqp-mjqx-wrvr)
- [Liputan Axorail soal rilis v2.10.0](https://axorail.com/signal-box/2026-12-26-mcp-reference-servers-v2-10-git-credential-leak-and-python-3-11-trap/)

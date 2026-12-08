---
title: "Interoperable Context, Konteks AI Lo Bisa Ikut Pindah Agent"
seoTitle: "Interoperable Context, Konteks AI Lo Bisa Ikut Pindah Agent"
seoDescription: "Empat raksasa AI sepakat bikin interoperable context supaya instruksi, skill, dan dokumen lo bisa dipakai di agent mana pun, ini isi suratnya dan batasnya."
description: "OpenAI, NVIDIA, Microsoft, dan Notion sepakat bikin standar supaya konteks AI lo bisa ikut pindah antar agent, ini isi surat terbukanya dan batas jujurnya."
category: berita
tags: ["interoperable context", "ai agent", "openai", "microsoft", "notion", "nvidia", "mcp"]
author: xdirga
publishedAt: 2026-12-08T12:35:00+07:00
status: published
featured: false
trending: false
cover: /covers/interoperable-context-openai-nvidia-microsoft-notion.jpg
coverAlt: "Ilustrasi abstrak kartu dokumen dan simpul yang saling terhubung dengan garis cahaya magenta dan cyan di atas latar teal gelap, tanpa teks dan tanpa karakter"
---

Bayangin lo pindah rumah tapi nggak boleh bawa furnitur. Kasur, meja, rak buku, semuanya harus ditinggal. Di rumah baru lo mulai lagi dari nol, beli ulang, susun ulang, dan berharap rasanya bakal sama kayak rumah lama. Kedengeran nggak masuk akal buat rumah, tapi buat AI agent, itu yang lo alamin tiap hari.

Lo susun instruksi panjang di satu agent, lo kasih dokumen dan contoh gaya kerja lo, agent itu jadi paham cara lo kerja. Terus lo pindah ke agent lain buat tugas yang beda, dan semua yang udah lo bangun tadi hilang. Lo ketik ulang dari nol, lo unggah ulang dokumen yang sama, lo jelasin ulang hal yang sama. Senin 7 Desember 2026, empat perusahaan besar AI bilang mereka mau ngubah keadaan itu.

## Apa Itu Interoperable Context

Interoperable context itu gagasan sederhana yang dampaknya bisa besar. Konteks lo, yaitu instruksi, skill, dokumen, dan artefak kerja lo, bisa ikut pindah antar AI agent lewat format dan protokol yang sama. Lo tetap bebas pilih agent yang paling cocok buat tiap tugas, tanpa harus ninggalin semua yang udah lo bangun di agent sebelumnya.

Definisi ini datang langsung dari surat terbuka yang diterbitkan di interoperable-context.org. Di sana ditulis kalau interoperable context memberi pelanggan kebebasan membagikan informasi mereka ke berbagai AI tools pilihan mereka, dan informasi itu bisa tersedia buat agent yang berbeda lewat format dan protokol umum, supaya orang bisa memilih alat yang berbeda buat tugas yang berbeda.

Buat yang belum familiar sama istilah agent, panduan [apa itu agen AI](/artikel/apa-itu-agen-ai/) di blog ini bisa jadi titik mulai yang bagus. Intinya, agent adalah program AI yang bisa ngerjain tugas buat lo, dan konteks adalah semua bahan yang bikin agent itu ngerti maksud lo.

## Empat Nama Besar, Satu Surat Terbuka

Yang bikin kabar ini layak diperhatiin bukan cuma idenya, tapi siapa yang tanda tangan di bawahnya. OpenAI, NVIDIA, Microsoft, dan Notion meluncurkan working group bernama Interoperable Context dan menerbitkan surat terbuka bersama pada Senin 7 Desember 2026. Kabar ini dikonfirmasi dua media teknologi di hari yang sama, dan suratnya sendiri bisa dibaca siapa pun di situs resminya.

Keempat perusahaan ini berkomitmen memperluas dukungan buat standar yang memungkinkan interoperable context. Di mana standar sudah ada, mereka adopsi dan kembangkan. Di mana belum ada, mereka kembangkan bersama seiring AI berkembang. Mereka juga mengundang partner industri lain buat bergabung.

Dua eksekutif ikut buka suara di hari peluncuran. Charles Lamanna, wakil presiden eksekutif Copilot, Agents and Platform di Microsoft, menulis kalau pelanggan harus memiliki dan mengontrol data yang menggerakkan agent mereka dan bisa memakainya di semua AI tools pilihan mereka. Ivan Zhao, pendiri sekaligus CEO Notion, menulis kalau konteks pelanggan adalah milik pelanggan dan harus bekerja di semua model dan semua agent.

## Yang Ikut Pindah dan Yang Tetap Tinggal

Bagian paling penting dari surat ini justru batasnya. Nggak semua data harus ikut pindah, dan suratnya bilang itu secara eksplisit. Tabel di bawah ini merangkum pembagiannya.

| Ikut pindah antar agent | Tetap privat di satu agent |
| --- | --- |
| Knowledge base yang dipakai bersama banyak agent | Riwayat percakapan |
| Plugin, skill, dan instruksi yang dipakai ulang dari satu sumber | Memori dan personalisasi |
| Dokumen dan artefak lain yang dibuat satu agent lalu dipakai agent lain | State internal lain |

Satu batas lagi datang dari sisi penyedia. Penyedia boleh melindungi informasi model dan sistem proprietary mereka, jadi bukan berarti semua yang ada di balik layar ikut dibuka.

Pembagian ini penting karena bikin janjinya realistis. Lo nggak dipaksa mindahin riwayat chat lo yang sifatnya pribadi cuma demi bisa pakai agent baru. Yang pindah itu bahan kerja lo, bukan jejak percakapan lo.

## Buat Siapa Ini Paling Kerasa

Surat itu nyebut empat kelompok yang paling diuntungkan kalau standar ini jalan. Bisnis bisa adopsi agent atau produk baru tanpa membuat ulang instruksi, skill, dokumen, dan artefak. Tim engineering bisa memakai coding agent baru yang sudah tahu cara kerja codebase mereka. Tim marketing atau support bisa menjalankan beberapa agent dari knowledge base yang sama dengan skill yang sama. Dan individu bisa mencoba agent baru sambil membawa dokumen, instruksi, dan skill mereka.

Buat lo yang cuma pakai satu agent buat satu hal, mungkin ini kedengeran jauh. Tapi buat lo yang udah bolak balik antara ChatGPT, Copilot, dan Notion AI, ini soal waktu yang selama ini kebuang buat ketik ulang. Sekali instruksi lo ditulis dengan baik, mestinya instruksi itu bisa dipakai di mana pun, bukan dikunci di satu aplikasi.

## Fondasinya Sudah Ada Sebelum Surat Ini

Yang menarik, surat ini nggak mulai dari nol. Fondasinya sudah terbentuk lewat standar yang dipakai luas, yaitu MCP, AGENTS.md, Agent Skills, dan Agent Plugins, yang sudah memudahkan pengguna memakai ulang konteks di berbagai agent.

MCP, atau Model Context Protocol, adalah standar open source buat menghubungkan aplikasi AI ke sistem eksternal. Lewat MCP, aplikasi AI seperti Claude atau ChatGPT bisa terhubung ke sumber data, alat, dan alur kerja. Artikel [Google Workspace MCP servers](/artikel/google-workspace-mcp-servers-cli-ga/) di blog ini pernah ngebahas salah satu wujud nyatanya.

Ada satu detail yang layak dicatat apa adanya. Anthropic tidak termasuk di antara empat pendiri working group ini, padahal MCP yang disebut sebagai fondasi adalah standar yang dipakai Claude. Suratnya sendiri tidak menjelaskan soal itu, jadi artikel ini juga tidak berspekulasi soal alasannya.

## Studi Kasus, Sehari Tanpa Ketik Ulang

Bagian ini cuma ilustrasi, bukan kejadian nyata. Tapi bayangin skenarionya jalan di kehidupan lo sehari hari.

Pagi hari, seorang staf marketing di Jakarta nyusun panduan brand dan daftar produk di ChatGPT. Siang harinya dia pindah ke Copilot buat nyusun materi kampanye, dan Copilot itu langsung paham panduan brand yang sama, tanpa dia ketik ulang. Sorenya dia buka Notion AI buat merapikan semuanya jadi dokumen tim, dan dokumen itu nyambung sama bahan yang sama dari pagi. Satu knowledge base, tiga agent, nol ketik ulang.

Hari ini skenario itu masih angan angan, karena tiap agent nyimpen konteksnya sendiri sendiri. Kalau interoperable context beneran jalan, hari kerja kayak gitu jadi mungkin. Dan yang bikin skenario ini beda dari sekadar janji, fondasi standarnya memang sudah ada dan sudah dipakai orang.

## Yang Jujur Saja Belum Ada

Di sinilah artikel ini harus jujur sama lo. Surat ini adalah pernyataan niat, bukan dokumen teknis. Belum ada spesifikasi teknis, jadwal rilis, atau daftar integrasi produk spesifik yang diterbitkan. Itu bukan kesimpulan artikel ini, itu yang tertulis di laporan soal peluncuran ini.

Artinya, belum ada yang bisa lo coba hari ini. Belum ada tanggal kapan fitur interoperabilitas ini muncul di ChatGPT, Copilot, atau Notion AI. Belum ada daftar produk yang pasti ikut. Yang ada baru komitmen empat perusahaan buat mengembangkan standar itu bersama, plus undangan buat perusahaan lain yang mau bergabung. Perusahaan yang mendukung interoperable context dan ingin bergabung ke working group bisa menghubungi join@interoperable-context.org.

Buat lo yang sering kecewa sama janji AI, sikap yang paling sehat di sini adalah antusias tapi sabar. Surat terbuka dari empat raksasa itu sinyal yang kuat, tapi sinyal bukan produk. Kalau lo mau ngecek sendiri sejauh mana klaim AI bisa dipercaya, panduan [cara cek jawaban AI klaim per klaim](/artikel/cara-cek-jawaban-ai-halusinasi-klaim-per-klaim/) di blog ini bisa lo pakai.

## Suratnya Sudah Ada, Standarnya Masih Ditulis

Sehari setelah surat ini terbit, belum ada yang berubah di layar lo. Agent lo masih nyimpen konteksnya sendiri, dan lo masih harus ketik ulang kalau pindah alat. Tapi buat pertama kalinya, empat perusahaan yang biasanya bersaing sepakat soal satu hal, yaitu konteks itu milik pelanggan, bukan milik platform.

Working group ini baru mulai kerja, dan standar yang mereka janjikan masih harus ditulis. Yang bisa lo lakukan sekarang cuma satu, yaitu perhatiin. Kalau suatu hari agent baru langsung paham cara kerja lo tanpa lo jelasin dari nol, lo bakal tahu dari mana asalnya. Dari surat yang terbit Senin kemarin, dan dari standar yang sekarang lagi ditulis bareng bareng.

## Sumber

- [Interoperable Context, surat terbuka](https://interoperable-context.org/)
- [PYMNTS, Tech Giants Team Up to Make AI Data Portable, 7 Desember 2026](https://www.pymnts.com/news/artificial-intelligence/2026/tech-giants-team-up-to-make-ai-data-portable/)
- [SiliconANGLE, Nvidia, Microsoft, OpenAI and Notion Form AI Data Interoperability Consortium, 7 Desember 2026](https://siliconangle.com/2026/12/07/nvidia-microsoft-openai-and-notion-form-ai-data-interoperability-consortium/)
- [Softwr, Nvidia, Microsoft, OpenAI, Notion Interoperable Context 2026](https://www.softwr.com/news/nvidia-microsoft-openai-notion-interoperable-context-2026)
- [Model Context Protocol](https://modelcontextprotocol.io/)

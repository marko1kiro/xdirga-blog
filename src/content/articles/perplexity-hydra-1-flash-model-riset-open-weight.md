---
title: "Perplexity Rilis Hydra 1 Flash, Model Riset 321B Open Weight"
seoTitle: "Perplexity Rilis Hydra 1 Flash, Model Riset 321B Open Weight"
seoDescription: "Hydra 1 Flash dari Perplexity adalah model riset web 321B open weight berlisensi MIT yang dilatih bekerja sebagai tim agen. Bobotnya gratis diunduh, menjalankannya tetap butuh mesin serius."
description: "Hydra 1 Flash dari Perplexity adalah model riset web 321B open weight berlisensi MIT yang dilatih bekerja sebagai tim agen. Bobotnya gratis diunduh, menjalankannya tetap butuh mesin serius."
category: berita
tags: ["Hydra 1 Flash", "Perplexity", "model open weight", "agen AI", "riset web"]
author: xdirga
publishedAt: 2026-12-17T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/perplexity-hydra-1-flash-model-riset-open-weight.jpg
coverAlt: "Ilustrasi beberapa simpul cahaya magenta dan cyan yang terhubung ke satu papan pesan pusat di latar teal gelap, tanpa teks dan tanpa karakter"
---

Bayangin lo lagi riset topik yang cabangnya banyak. Satu agen AI disuruh membuka puluhan halaman, memeriksa sumber primer, lalu menyusun jawaban bersitasi. Dia bisa saja selesai, tapi antreannya panjang karena semua pekerjaan menumpuk di satu kepala. Perplexity baru saja merilis jawaban versi mereka buat masalah itu, dan namanya Hydra 1 Flash.

Model ini diumumkan 16 Desember 2026 waktu Amerika Serikat. Ukurannya 321 miliar parameter dengan arsitektur mixture of experts, dan hanya 8 dari 288 expert yang aktif untuk tiap token. Dia dilatih lanjutan dari GLM 5.3 Flash memakai reinforcement learning asinkron berskala besar, khusus buat riset web oleh satu agen maupun tim agen. Bobotnya dibuka ke publik di Hugging Face dengan lisensi MIT, jadi siapa pun boleh mengunduh dan memakainya, termasuk buat keperluan komersial sesuai syarat lisensinya.

## Timnya Satu Model yang Diperbanyak

Bagian paling menarik dari Hydra bukan ukurannya. Yang beda adalah cara dia dilatih. Beberapa salinan model yang sama berbagi bobot yang sama persis, lalu masing masing menjalankan pencarian web dan kode di sandbox JavaScript. Mereka berkoordinasi secara asinkron lewat papan pesan bersama, jadi satu peer bisa lanjut menggali sumber sementara peer lain memeriksa temuan yang sudah masuk.

```text
Peer 1 mencari sumber primer ─────┐
Peer 2 memeriksa klaim angka ─────┼─► papan pesan bersama ─► jawaban bersitasi
Peer 3 membuka halaman lawan ─────┤
Peer 4 menyusun draf akhir ───────┘
```

Perplexity menyebut pelatihannya murni reinforcement learning, tanpa supervisi pada pesan antar agen. Artinya cara mereka membagi tugas dan saling mengabari tidak diajari lewat contoh percakapan buatan manusia. Perilaku tim itu muncul dari latihan mencoba, gagal, lalu mendapat imbalan saat hasil risetnya bagus. Skala latihannya juga tidak main main. Sekitar 212 miliar token dilatih di 12.000 sandbox memakai 1.000 GPU NVIDIA GB300 selama kurang lebih lima hari.

Blog ini pernah membahas [Perplexity Decider yang masuk NVIDIA NIM](/artikel/perplexity-decider-masuk-nvidia-nim-endpoint-gratis/) sebagai model keputusan. Hydra ini lompatan yang lain lagi, karena yang dijual Perplexity sekarang adalah model risetnya sendiri yang bobotnya dibuka.

## Angka yang Boleh Lo Percaya, Angka yang Harus Lo Saring

Ada dua lapis angka di pengumuman ini dan lo wajib memisahkannya. Lapis pertama adalah WANDR, benchmark riset web buatan Perplexity sendiri. Di sana satu agen Hydra diklaim mengungguli model dasarnya lebih dari 35 poin persentase pada usaha yang setara, melewati Claude Sonnet 5.5, dan menyamai Claude Opus 5.5 dengan biaya per tugas lebih rendah. Menaikkan tim dari satu peer ke empat peer pada usaha tinggi menaikkan rata rata reward dari 65,5 persen ke 80,6 persen, sementara latensi hasil pemodelannya turun dari 97 menit ke 69,3 menit. Ingat baik baik, latensi itu hasil pemodelan mereka, dan benchmarknya punya mereka sendiri.

Lapis kedua lebih meyakinkan karena diukur pihak luar. Vals AI mengevaluasi Hydra memakai harness dan alat pencarian eksternal, di luar kandang Perplexity. Di Legal Research Bench v2, Hydra jadi model open weight nomor satu per 16 Desember 2026 dengan skor 55,77 persen pada biaya 0,09 dolar per tugas. Model dasarnya hanya 47,60 persen pada biaya 0,23 dolar per tugas. Di Finance Agent v2.1, Hydra naik ke 63,52 persen pada 0,06 dolar per tugas, melawan 60,59 persen pada 0,07 dolar dari model dasarnya.

Hitungan sederhana dari angka Vals AI itu begini, dan ini hitungan gue sendiri. Seratus tugas riset hukum setara benchmark tadi biayanya sekitar 9 dolar memakai Hydra, melawan sekitar 23 dolar memakai model dasarnya, dengan skor Hydra yang lebih tinggi. Selisihnya 14 dolar per seratus tugas. Itu bukan janji tagihan lo nanti, karena tugas nyata lo bisa jauh lebih panjang dari tugas benchmark. Tapi arahnya jelas. Model yang dilatih khusus buat riset ternyata bisa lebih akurat sekaligus lebih murah daripada fondasi umumnya.

## Gratis Diunduh, Mahal Dijalankan

Di sinilah lo jangan sampai salah baca judul berita mana pun, termasuk artikel ini. Bobot Hydra gratis diunduh dengan lisensi MIT dalam format terkuantisasi FP8 GPTQ. Harness dan CLI Rust pendampingnya juga dibuka di GitHub. Tapi model 321 miliar parameter tetap model raksasa. Menjalankannya di mesin sendiri butuh perangkat keras kelas server, bukan laptop yang biasa lo pakai buat ngetik dan nonton.

Jalur yang realistis buat kebanyakan orang adalah harness resminya yang terhubung ke API Perplexity. Perintah awalnya persis seperti yang ditulis di kartu model resmi.

```bash
cargo install --locked --git https://github.com/perplexityai/hydra.git hydra-harness
hydra chat --model perplexity/hydra-1-flash --peers 4 --allow-shell
```

Syaratnya macOS atau Linux dengan Rust 1.95 atau lebih baru, plus kunci API Perplexity yang lo pasang sebagai variabel lingkungan. Panggilan API bisa menimbulkan biaya, jadi sesi empat peer yang lo biarkan jalan berjam jam tetap akan menggerus saldo. Kalau lo memang punya server GPU sendiri, bobotnya bisa lo sajikan lokal memakai mesin inferensi yang kompatibel dengan OpenAI seperti vLLM atau SGLang, lalu CLI Hydra lo arahkan ke endpoint itu.

Buat gambaran skala yang lebih membumi, artikel [Ollama buat menjalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) membahas model yang memang muat di perangkat rumahan. Hydra berada di ujung sebaliknya. Dia gratis secara lisensi, bukan gratis secara listrik dan perangkat keras. Yang juga bisa lo coba tanpa instalasi apa pun adalah [Hugging Face Spaces buat mencoba model AI dari browser](/artikel/hugging-face-spaces-coba-ribuan-model-ai-gratis/), walaupun Hydra sendiri tidak dijanjikan tersedia sebagai demo klik langsung di sana.

## Satu Bendera Kuning yang Wajib Lo Tahu

Perintah contoh resmi di atas memakai flag allow shell. Flag itu mengizinkan agen menjalankan perintah lokal dengan izin akun lo. Buat alat riset yang membuka halaman web asing dan menulis kode sendiri, itu permukaan risiko yang nyata. Rekomendasi dari README resminya adalah menjalankan harness di sandbox Docker atau lingkungan sekali pakai sejenisnya. Jangan jalankan dia langsung di mesin utama yang menyimpan dokumen kerja dan kunci akses lo.

Ada juga hal yang belum diumumkan di kartu model resmi yang gue baca. Kualitas bahasa Indonesianya tidak disebut, kebutuhan GPU minimum buat menjalankan bobotnya sendiri tidak ditulis sebagai angka pasti, dan tidak ada janji demo gratis buat pengguna umum. Artikel ini tidak akan mengarang tiga hal itu.

Jadi posisi Hydra 1 Flash hari ini jelas. Buat pengembang dan tim riset yang punya anggaran API atau server GPU, ini model open weight serius yang dilatih bekerja sebagai tim dan sudah diuji pihak luar dengan hasil kuat. Buat pengguna biasa, nilai beritanya ada di arah industrinya. Perplexity yang dulu dikenal sebagai mesin jawaban di atas model orang lain sekarang merilis model risetnya sendiri dan membuka bobotnya ke publik. Kalau lo penasaran, langkah paling aman adalah membaca kartu model resminya dulu, lalu memutuskan apakah lo mau mencoba harnessnya di lingkungan terpisah dengan batas biaya yang lo tetapkan sendiri sejak awal.

## Sumber

- [Kartu model resmi perplexity ai hydra 1 flash di Hugging Face](https://huggingface.co/perplexity-ai/hydra-1-flash)
- [AI Oriens, Perplexity releases open weight research model Hydra 1 Flash](https://ai-oriens.com/en/news/perplexity-hydra-1-flash/)
- [ExplainX, Perplexity Hydra 1 Flash MIT weights and benchmarks](https://explainx.ai/blog/perplexity-hydra-1-flash-open-weights-321b-mit-glm-5-3-flash-wandr-legal-research-bench-december-2026)
- [Repositori harness resmi perplexityai hydra di GitHub](https://github.com/perplexityai/hydra)

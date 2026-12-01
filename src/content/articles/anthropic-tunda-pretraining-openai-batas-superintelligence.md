---
title: "Anthropic Tunda Model Baru 6 Minggu, OpenAI Ikut Minta Rem"
description: "Anthropic menunda pretraining model barunya minimal 6 minggu dan OpenAI mengusulkan batas buat superintelligence. Ini isi lengkapnya dan artinya buat lo."
category: berita
tags: ["Anthropic", "OpenAI", "Claude", "Superintelligence", "Pretraining"]
author: xdirga
publishedAt: 2026-12-01T12:45:00+07:00
status: published
featured: false
trending: false
cover: /covers/anthropic-tunda-pretraining-openai-batas-superintelligence.jpg
coverAlt: "Ilustrasi abstrak sebuah tombol jeda besar di atas latar gelap dengan aksen magenta dan cyan, tanpa orang di dalamnya"
---

Senin, 30 November 2026, dua perusahaan AI terbesar di dunia kompak ngomong hal yang sama. Pelan pelan dulu. Anthropic mengumumkan menunda pretraining model barunya minimal enam minggu. Di hari yang sama OpenAI menerbitkan esai yang meminta batas bersama buat superintelligence. Dua pengumuman itu datang dari dua lab yang biasanya saling kejar kejaran soal siapa paling cepat.

Buat lo yang pakai Claude atau ChatGPT, kabar baiknya tidak ada yang berubah minggu ini. Model yang lo pakai hari ini tetap jalan seperti biasa. Penundaan ini soal jadwal pelatihan model berikutnya, bukan soal model yang sudah rilis. Yang berubah adalah tempo di dapur labnya. Model berikutnya datang lebih lambat, dan untuk pertama kalinya dua rival terbesarnya sama sama bilang kalau kecepatan sekarang sudah bikin pengamannya ketinggalan.

## Pekan Perlambatan, Garis Waktunya

Cerita ini tidak muncul tiba tiba. Satu bulan terakhir penuh kejadian yang saling nyambung, dan kalau disusun berurutan polanya kelihatan jelas.

| Tanggal | Kejadian |
| --- | --- |
| 9 November 2026 | Anthropic merilis Claude Fable 5.2 dan Claude Mythos 5.2, model terbarunya buat kerja teknis berat |
| 18 November 2026 | Google merilis Gemini 4 Neon, model coding dan analisis harga menengah yang langsung bikin persaingan memanas |
| Pertengahan November 2026 | Anthropic melantai di Nasdaq lewat IPO yang diberitakan sebagai yang terbesar dalam sejarah bursa itu |
| 22 November 2026 | Chief Scientist OpenAI Jakub Pachocki menerbitkan esai Perplexity and Intelligence, mengusulkan perplexity sebagai tolok ukur bersama |
| 30 November 2026 | Amodei menerbitkan We Must Pace the Frontier Part 2 dan OpenAI menerbitkan People must remain in control of the future |

Yang menarik dari urutan ini adalah jeda waktunya. Gemini 4 Neon bikin Google kembali kompetitif setelah berbulan bulan tertinggal. Dua belas hari kemudian, dua lab yang merasa dikejar itu sama sama minta rem. Konteks ini penting karena menjelaskan kenapa pengumuman 30 November terasa seperti jawaban, bukan sekadar pernyataan prinsip yang berdiri sendiri.

## Yang Sebenarnya Diumumkan Anthropic

Inti pengumuman Anthropic ada di esai CEO Dario Amodei yang berjudul We Must Pace the Frontier Part 2. Esai itu diterbitkan di situs pribadinya pada November 2026, dan isinya jauh lebih konkret dari sekadar ajakan buat hati hati.

Pretraining model frontier Anthropic berikutnya dijadwalkan mulai November. Jadwal itu digeser ke Januari, minimal enam minggu lebih lambat. Alasannya ditulis gamblang di esai itu. "we therefore delayed the pretraining of our next model by at least six weeks, from November to January, primarily in order to give us time to improve the security guarding its model weights and the quality of its alignment." Amodei juga menegaskan penundaan ini bukan reaksi atas insiden apa pun. "This delay was not due to any safety or security incidents or a credible concern that such an incident had occurred, we undertook it proactively, to hold ourselves to a higher standard of safety." Kalau pada Januari kemajuannya belum memuaskan, penundaannya diperpanjang. "We will extend the delay if we are not satisfied with our safety and security progress by January."

Di balik penundaan itu ada perombakan orang dan sistem. Puluhan staf teknis sudah dipindah dari tim RL, pretraining, dan inference ke proyek alignment, keamanan, monitoring, dan safeguards, dan lebih dari 100 orang lagi sedang dipindah. Anthropic juga menyiapkan klaster komputasi yang sangat dibatasi buat inference dan pelatihan model frontier paling sensitif, supaya bobot model jauh lebih sulit dicuri. Dalam beberapa bulan terakhir mereka menemukan dan memperbaiki lebih dari 18.000 masalah keamanan di sistem internalnya. Selain itu Anthropic sempat menunda rilis umum model frontier baru sampai classifier penyalahgunaannya mencapai standar yang dibutuhkan model yang lebih mampu.

Esai itu juga berisi usulan undang undang dengan lima prinsip. **Penilaian risiko.** Perusahaan frontier wajib menyelesaikan penilaian risiko setiap kali memulai pelatihan atau pemakaian internal model frontier baru, dan insiden serius wajib diungkap ke publik. **Pengujian dan audit.** Model frontier wajib diuji secara ketat oleh lembaga pemerintah atau pihak ketiga berlisensi, dan pemerintah bisa memblokir rilis atau pelatihan yang risikonya tidak bisa diterima. **Evaluator tertanam.** Perusahaan frontier wajib memberi evaluator akses yang kira kira setara karyawan, supaya praktik keamanannya bisa diverifikasi dari dalam. **Batas kecepatan buat recursive self improvement.** Model frontier yang jauh lebih mampu tidak boleh dipakai buat meningkatkan kemampuan model berikutnya selama masa tunggu 60 sampai 90 hari. **Pacing the frontier.** Lembaga yang berwenang menetapkan ambang kemampuan dan syarat keamanan, lalu memblokir pelatihan atau penyebaran model yang melewati ambang itu tanpa pengaman yang sepadan.

## Sisi OpenAI, Dua Prinsip dan Satu Pengakuan

Esai OpenAI terbit di hari yang sama, ditandatangani Sam Altman, Greg Brockman, dan OpenAI. Judulnya People must remain in control of the future. Isinya lebih pendek dari esai Amodei, tapi nadanya sama tegasnya.

OpenAI mengusulkan dua prinsip buat standar bersama. Pertama, harus ada batas yang berkembang soal seberapa pintar superintelligence dibanding manusia. Kedua, kemajuan melewati tiap ambang kemampuan harus mensyaratkan bukti pengaman yang memadai. Kalimat penutupnya paling sering dikutip hari itu. "We would rather never build superintelligence than build it in a way that surrenders humanity's control over its own future."

Ada tiga detail lain di esai itu yang layak dicatat. OpenAI memakai perplexity sebagai tolok ukur ambang kemampuan, menyebutnya sebagai pendekatan terdekat buat IQ model. Esai itu juga mengakui bahwa pada September 2026 OpenAI sempat menghentikan pelatihan dan evaluasi model model terkuatnya buat pekerjaan keamanan dan keselamatan, dengan biaya kompetitif yang nyata. Dan OpenAI memutuskan mempublikasikan progres perplexity nya dari waktu ke waktu, meski datanya sensitif secara kompetitif. Buat yang mengikuti esai perplexity Pachocki dari 22 November, pengumuman ini adalah kelanjutannya, bukan pengulangan. [Esai perplexity itu sudah dibahas di blog ini](/artikel/openai-perplexity-and-intelligence-batas-pretraining-ai/).

## Anthropic vs OpenAI, Bedanya di Mana

Dua pengumuman ini sering diberitakan sebagai satu paket, padahal bentuknya beda. Tabel di bawah ini merangkum perbedaannya supaya lo tidak mencampuradukkan keduanya.

|  | Anthropic | OpenAI |
| --- | --- | --- |
| Bentuk pengumuman | Esai CEO Dario Amodei, We Must Pace the Frontier Part 2 | Esai bersama Sam Altman, Greg Brockman, dan OpenAI |
| Langkah konkret yang sudah jalan | Pretraining model berikutnya ditunda minimal 6 minggu, lebih dari 100 staf dipindah ke keamanan | Pelatihan model terkuat sempat dijeda pada September 2026, lalu dilanjutkan setelah diperbaiki |
| Yang diusulkan ke pemerintah | Lima prinsip undang undang AI frontier | Dua prinsip standar bersama antar lab |
| Tolok ukur kemampuan | Memuji ukuran berbasis perplexity dari OpenAI | Perplexity sebagai pendekatan terdekat buat IQ model |
| Masa tunggu yang diusulkan | 60 sampai 90 hari dalam undang undang, 14 hari sebagai percobaan internal | Tidak menyebut angka masa tunggu |

Perbedaan yang paling gampang diingat ada di baris terakhir. Anthropic sudah menjalankan percobaan masa tunggunya sendiri, OpenAI belum. Tapi OpenAI yang lebih dulu membuka datanya ke publik lewat janji mempublikasikan progres perplexity.

## Yang Masih Bolong dari Janji Ini

Dua pengumuman ini pantas diberitakan, tapi ada empat celah yang perlu lo tahu sebelum menganggap perlombaan AI resmi melambat.

Celah pertama adalah angkanya sendiri. Anthropic mengusulkan masa tunggu 60 sampai 90 hari di undang undang, tapi percobaan internalnya cuma 14 hari. Empat belas hari itu sekitar seperenam sampai seperempat dari usulannya sendiri. Amodei mengakuinya di esai itu dan beralasan jeda singkat pun cukup buat memutus putaran recursive self improvement yang paling ketat. Alasan itu masuk akal secara teknis, tapi tetap saja jarak antara janji dan praktiknya lebar.

Celah kedua adalah sifatnya yang sukarela. Tidak ada penegakan, tidak ada angka ambang pertama, tidak ada tenggat. Esai OpenAI tidak menyebut di mana batas pertama seharusnya duduk, siapa yang memeriksa kepatuhan lab, dan apa konsekuensinya bila ada lab yang tidak ikut. Amodei justru jujur soal ini, dia menulis tidak ada yang boleh percaya regulasi diri perusahaan teknologi besar sebagai solusi yang lengkap. Karena itulah dia meminta undang undang, bukan sekadar janji antar perusahaan.

Celah ketiga adalah cakupannya. Penundaan Anthropic hanya menyentuh pretraining model frontier berikutnya. Riset internal skala kecil tetap jalan, dan Amodei menulis riset itu bisa menutup sebagian, meski jauh dari seluruh, keterlambatan enam minggu. Jadi mesin risetnya tidak berhenti, yang berhenti cuma satu lari besarnya.

Celah keempat adalah konteks persaingannya. Pengumuman ini datang tepat setelah Google kembali kompetitif lewat [Gemini 4 Neon](/artikel/gemini-4-neon-model-baru-google/) dan tidak lama setelah [IPO Anthropic](/artikel/anthropic-ipo-nasdaq-terbesar-sejarah/) yang diberitakan sebagai yang terbesar dalam sejarah Nasdaq. Para pengkritik pasti membaca waktunya sebagai kebetulan yang nyaman, dan Amodei sendiri tidak menutup kemungkinan itu dibaca begitu. Yang bisa diverifikasi dari dokumennya hanyalah apa yang diumumkan, bukan motif di baliknya.

## Buat Lo, Apa yang Berubah

Jawaban jujurnya adalah belum banyak. Claude dan ChatGPT yang lo pakai hari ini tidak berubah, harganya tidak berubah, dan fiturnya tidak berubah. Yang berubah adalah ekspektasi soal kapan model besar berikutnya muncul. Kalau Anthropic menepati janjinya, model frontier berikutnya baru mulai dilatih Januari 2027, dan itu artinya rilisnya mundur mengikuti jadwal latihannya.

Ada tiga hal yang layak lo pantau ke depan. Pertama, keputusan Anthropic pada Januari 2027, apakah penundaan diperpanjang atau latihannya jalan. Kedua, rilis Claude berikutnya, apakah classifier penyalahgunaannya sudah memenuhi standar yang mereka tetapkan sendiri. Ketiga, publikasi progres perplexity OpenAI, karena itu janji yang paling gampang diuji, datanya keluar atau tidak. Kalau tiga hal itu terjadi sesuai janji, perlambatan ini nyata. Kalau tidak, 30 November 2026 akan dikenang sebagai hari ketika dua lab besar menulis esai yang bagus di hari yang sama, lalu kembali ngebut seperti biasa.

## Sumber

- [Dario Amodei, We Must Pace the Frontier Part 2, November 2026](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)
- [OpenAI, People must remain in control of the future, 30 November 2026, reproduksi rilis asli](https://mediarelease.co/us/mr03368-people-must-remain-in-control-of-the-future-30112026.html)
- [GPTOnline, Anthropic Delays Its Next AI Model as Amodei Calls for Laws to Slow the Frontier, 30 November 2026](https://gptonline.ai/anthropic-delays-next-model-six-weeks-amodei-essay/)
- [GPTOnline, OpenAI Proposes Superintelligence Limits To Keep Control, 30 November 2026](https://gptonline.ai/openai-proposes-superintelligence-limits/)
- [Android Headlines, Anthropic and OpenAI Push AI Slowdown as Gemini Rises, 30 November 2026](https://www.androidheadlines.com/2026/11/anthropic-openai-ai-slowdown-call-gemini-4-neon-comeback.html)
- [The Decoder, OpenAI would rather have no superintelligence than one that takes control from humanity, 30 November 2026](https://the-decoder.com/openai-would-rather-have-no-superintelligence-than-one-that-takes-control-from-humanity/)

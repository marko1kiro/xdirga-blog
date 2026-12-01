---
title: "Claude Temukan Celah Enkripsi Kuantum, Internet Lo Aman"
description: "Claude menemukan serangan kuantum teoretis ke enkripsi ML-KEM dan ML-DSA. Panel independen CIRG menilai internet lo tetap aman, ini penjelasan lengkapnya."
category: berita
tags: ["Anthropic", "Claude", "Enkripsi Kuantum", "ML-KEM", "ML-DSA", "Pascakuantum", "CIRG"]
author: xdirga
publishedAt: 2026-12-01T17:00:00+07:00
status: published
featured: false
trending: false
cover: /covers/anthropic-claude-celah-enkripsi-kuantum-ml-kem-ml-dsa.jpg
coverAlt: "Ilustrasi abstrak kisi geometris bercahaya magenta dan cyan di atas latar teal gelap, tanpa teks dan tanpa karakter"
---

Beberapa hari sebelum Anthropic buka suara, linimasa sudah lebih dulu panik. Ada yang bilang RSA sudah bobol, ada yang bilang semua enkripsi internet tinggal menunggu waktu. Senin malam, 30 November 2026 waktu Amerika Serikat, Anthropic akhirnya merilis jawabannya, empat paper teoretis tentang kriptografi lattice yang ditemukan model riset internal Claude yang belum dirilis ke publik. Dan jawabannya jauh lebih tenang daripada rumornya.

Inti temuannya memang besar. Claude menemukan algoritma kuantum yang secara teori bisa menyerang matematika di balik ML-KEM dan ML-DSA, dua standar enkripsi pascakuantum pilihan NIST. Tapi kata yang paling penting di kalimat itu adalah secara teori. Panel independen berisi 21 kriptografer sudah memeriksa hasilnya lebih dulu dan menyimpulkan serangan ini tidak praktis. Bahkan 2 pangkat 1000 operasi kuantum pun masih jauh dari cukup buat menjalankannya pada parameter standar yang dipakai hari ini.

## Rumor Duluan, Fakta Belakangan

Kepanikan itu tidak muncul dari udara kosong. Selama beberapa hari sebelum pengumuman, klaim yang belum terverifikasi beredar di kanal kanal kripto, salah satunya menuduh sebuah lab AI sudah memecahkan RSA-2048. Spekulasi makin panas waktu Cryptography Incident Review Group, panel kriptografer independen yang baru dibentuk, memasang tautan placeholder di situsnya buat pernyataan yang akan datang.

Beberapa orang yang sudah membaca hasilnya lebih dulu justru berusaha menenangkan. Ilmuwan komputer Scott Aaronson menulis di blognya pada hari Jumat sebelum pengumuman, terobosan ini "will not lead to imminent danger for any currently deployed cryptosystems." Peneliti kriptografi terapan Nadim Kobeissi, yang sempat meninjau temuan Anthropic sebelum dipublikasikan, menyebutnya "deeply remarkable cryptographic result" yang "seems to have been entirely discovered by prompting Claude."

Setelah papernya terbit, duduk perkaranya jadi jelas. Hasil ini hanya menyangkut enkripsi berbasis lattice, bukan RSA yang dipakai di sebagian besar internet. Bitcoin dan Ethereum juga tidak kena, karena keduanya memakai kriptografi kurva eliptik buat tanda tangan transaksi, wilayah matematika yang sepenuhnya berbeda. Kalau lo sempat baca klaim RSA bobol di linimasa minggu lalu, itu rumor yang sudah terbantahkan. [Cara membedakan klaim AI yang bisa dipercaya dan yang cuma rame doang sudah pernah dibahas di blog ini](/artikel/cara-cek-jawaban-ai-halusinasi-klaim-per-klaim/).

## Empat Paper Sekaligus, Satu yang Bikin Kaget

Anthropic tidak merilis satu paper, melainkan empat paper sekaligus, lengkap dengan bukti formal yang ditulis dalam Lean 4, bahasa buat memformalkan pembuktian matematika supaya bisa dicek mesin.

| Paper | Isi | Halaman | Pernyataan utama |
| --- | --- | --- | --- |
| 1 | Galactic quasi-polynomial quantum algorithms for integral and module lattices | 283 | 81 |
| 2 | Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP | 114 | 24 |
| 3 | A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates | 95 | 19 |
| 4 | Public-key encryption from GapSVP within Õ(n), classically | 49 | 8 |

Paper pertama adalah yang bikin heboh. Isinya algoritma kuantum yang menyelesaikan beberapa masalah lattice, termasuk search Module-LWE, dalam waktu kuasi polinomial. Module-LWE adalah masalah sulit yang jadi fondasi ML-KEM. Judulnya sendiri sudah memberi peringatan, kata Galactic di sana bukan gaya gayaan. Abstrak papernya menulis terus terang kalau algoritmanya bersifat galactic dan tidak praktis buat parameter ML-KEM dan ML-DSA.

Tiga paper lainnya justru kabar baik. Paper kedua dan ketiga memperluas reduksi antar masalah lattice dasar, semacam jembatan pembuktian yang memperkuat teori di balik lattice tak terstruktur. Paper keempat membangun enkripsi kunci publik dari masalah GapSVP. Menurut panel CIRG, temuan temuan ini memperkuat fondasi teoretis kriptografi berbasis lattice tak terstruktur, jenis lattice yang kurang efisien tapi menawarkan lebih sedikit celah serangan.

Bagian yang bikin rilis ini beda dari pengumuman biasa adalah bukti Lean 4 nya. Total ada 132 pernyataan utama dan 190 pernyataan lanjutan yang diformalkan dan dicek mesin. Pernyataan pernyataan itu tidak mengasumsikan konjektur apa pun dan tidak mengandalkan teorema terbitan tanpa bukti, karena hasil hasil yang dikutip ikut diformalkan beserta buktinya. Siapa pun bisa mengunduh repo itu dan menjalankan pemeriksaannya sendiri, meski butuh waktu sekitar satu jam lebih di mesin 12 core.

## Seberapa Mustahil Serangan Ini Dijalankan

Kata galactic di dunia teori kompleksitas artinya begini, sebuah algoritma bisa lebih cepat secara teori, tapi konstanta dan ukurannya sedemikian besar sampai di dunia nyata dia kalah telak dari cara lama. Anthropic sendiri menulis di repo GitHubnya, "The results are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA."

Panel CIRG memberi gambaran angkanya. Buat parameter terkecil sekalipun, ML-KEM-512 dan ML-DSA-44, serangan baru ini butuh komputasi yang jauh lebih besar daripada serangan terbaik yang sudah dikenal, dan serangan lama itu sendiri sudah jauh di luar jangkauan praktis. Bahkan 2 pangkat 1000 operasi kuantum masih jauh di bawah biaya yang dibutuhkan serangan ini. Sebagai pembanding, seluruh alam semesta yang bisa diamati berisi kira kira 2 pangkat 265 atom. Angka 2 pangkat 1000 itu sekitar 10 pangkat 301, jauh di atas jumlah atom di alam semesta.

Ada satu detail yang menjelaskan kenapa angka angkanya sedemikian ekstrem. Serangan ini makin kuat saat derajat n dari komponen lattice membesar. Padahal ML-KEM dan ML-DSA menjaga n tetap di 256 dan menaikkan keamanan lewat rank k, jumlah komponennya. ML-KEM-512 memakai rank 2, ML-KEM-768 rank 3, ML-KEM-1024 rank 4, semuanya dengan n 256. Serangan ini menyerang arah yang tidak pernah dipakai standar itu buat tumbuh.

Tiga peneliti independen yang membaca papernya sebelum terbit bilang ke NPR, serangan ini butuh komputer kuantum dengan sedikitnya 21.000 qubit. Mesin seperti itu tidak ada hari ini. Ilmuwan komputer MIT Vinod Vaikuntanathan merangkumnya dengan kalimat yang susah dibantah, "The attack is only relevant in a world where there are quantum computers larger than the Earth or more. It's very, very theoretical."

## Kenapa Internet Lo Tetap Aman

Anthropic sendiri yang paling dulu meredam kepanikan. Di post X nya perusahaan itu menulis, "The results do not have practical, real-world consequences for today's security systems." Anthropic juga menegaskan masih percaya ML-KEM dan ML-DSA adalah "two of the strongest public key algorithms available." Yang turun, kata mereka, adalah keyakinan jangka panjang terhadap lattice terstruktur, bukan keamanan standar hari ini.

Panel CIRG sampai pada kesimpulan yang sama dari arah yang berbeda. Mereka menulis serangan ini "falls far short of compromising the current NIST standards" dan merekomendasikan migrasi ke kriptografi pascakuantum tetap dilanjutkan. Alasannya masuk akal, menunda migrasi justru membuat orang bertahan lebih lama pada sistem lama yang bisa dibobol dengan sumber daya kuantum yang jauh lebih kecil daripada yang dibutuhkan serangan baru ini.

Ada tiga lapis pengaman lain yang sering luput dari keramaian. Serangan ini tidak memberi peningkatan apa pun buat serangan klasik, dan tidak ada peningkatan serangan kuantum ke lattice tak terstruktur. Chrome sejak akhir 2024 sudah melindungi koneksi dengan hibrida ML-KEM dan X25519 klasik, dan Apple memakai pendekatan serupa buat iMessage lewat PQ3. Penyerang harus membobol dua lapis sekaligus. Dan di hari yang sama dengan rilis paper ini, Anthropic juga mengumumkan penundaan pretraining model berikutnya, kabar yang [sudah dibahas terpisah di blog ini](/artikel/anthropic-tunda-pretraining-openai-batas-superintelligence/) dan tidak ada hubungannya dengan isi paper lattice ini.

## Yang Berubah Buat Jangka Panjang

Kalau semuanya aman, kenapa rilis ini tetap penting. Jawabannya ada di kata asimtotik. Signifikansi serangan ini bukan di parameter hari ini, melainkan di cara keamanan standar itu tumbuh kalau parameternya diperbesar dengan cara tertentu. CIRG menulis, kalau standar ini diskalakan dengan cara tertentu, keamanan kuantumnya akan tumbuh jauh lebih lambat daripada yang selama ini diyakini. Mereka juga menulis terus terang, "It is reasonable to expect that the attack will be improved in the near future." Pertanyaan kuncinya adalah apakah perbaikan itu nanti benar benar memangkas biaya pembobolan standar NIST atau tidak.

Itu sebabnya rekomendasi CIRG tidak berhenti di lanjutkan saja. Mereka meminta pengguna standar NIST memilih level keamanan tertinggi yang bisa didukung aplikasinya, memakai skema hibrida yang menggabungkan fondasi matematika berbeda, dan merancang sistem yang lincah, sehingga satu skema bisa diganti cepat kalau suatu hari dibutuhkan. Mereka juga mendesak NIST dan badan standar lain buat memprioritaskan standardisasi sistem kunci publik tambahan dengan desain yang beragam, meski harus mengorbankan sedikit efisiensi.

Anthropic bukan pertama kali menemukan celah kripto dengan bantuan Claude. Pada Juli 2026 perusahaan itu mengungkap serangan berbantuan AI ke HAWK, kandidat skema tanda tangan pascakuantum, plus serangan yang lebih cepat ke AES dengan ronde yang dikurangi. Tidak satu pun temuan itu memengaruhi sistem produksi. Polanya sama, AI dipakai buat menguji batas, hasilnya dibuka ke publik, dan komunitas kriptografi yang menilai seberapa jauh dampaknya.

## Yang Perlu Lo Lakukan

Buat lo yang memakai internet seperti biasa, jawabannya singkat, tidak ada yang perlu lo ubah hari ini. Perbankan online, aplikasi pesan, dan situs terenkripsi lo sama amannya seperti minggu lalu. Satu satunya kebiasaan yang tetap layak dijaga adalah memperbarui browser, sistem operasi, dan aplikasi lo secara berkala, karena algoritma baru memang datang lewat pembaruan itu.

Buat yang membangun atau mengoperasikan sistem, pesannya sedikit berbeda. Lanjutkan migrasi ke kriptografi pascakuantum, pilih level keamanan tertinggi yang sanggup lo dukung, dan rancang sistem lo supaya skemanya bisa diganti tanpa bongkar total. [Claude Ship, alat review pull request dari Anthropic, sudah dibahas di blog ini](/artikel/claude-ship-anthropic-review-perbaiki-setujui-pull-request/) dan menunjukkan pola yang sama, AI yang menguji dan memperbaiki sistem, bukan AI yang meruntuhkannya diam diam.

Kabar ini pada akhirnya bukan cerita tentang enkripsi yang bobol. Ini cerita tentang AI yang menemukan retakan teoretis di fondasi yang selama ini dianggap kokoh, lalu menyerahkannya ke publik beserta bukti yang bisa dicek mesin dan panel independen yang menilai tanpa tedeng aling aling. Fondasi itu tetap berdiri, tapi dunia kriptografi sekarang tahu di mana retaknya dan ke mana harus memperkuat.

## Sumber

- [Anthropic, Four papers on lattices: a Lean 4 formalization, repo GitHub formal-math](https://github.com/anthropics/formal-math/tree/main/lattices)
- [Cryptography Incident Review Group, Initial Assessment of Anthropic's Findings on Lattice Cryptography, 30 November 2026](https://cirg.org/statements/1/)
- [Associated Press via TechXplore, Anthropic says it found a theoretical way to crack encryption that protects the internet, 1 Desember 2026](https://techxplore.com/news/2026-12-anthropic-theoretical-encryption-internet.html)
- [NPR via WAMC, Anthropic has found a theoretical way to crack advanced encryption, 30 November 2026](https://www.wamc.org/2026-11-30/anthropic-has-found-a-theoretical-way-to-crack-advanced-encryption)
- [Notebookcheck, Anthropic's lattice findings: What they mean for your online banking, 1 Desember 2026](https://www.notebookcheck.net/Anthropic-s-lattice-findings-What-they-mean-for-your-online-banking.1464208.0.html)
- [CryptoBriefing, Anthropic releases lattice cryptography papers, says quantum attack has no practical impact today, 1 Desember 2026](https://cryptobriefing.com/anthropic-lattice-cryptography-quantum/)
- [Quantum Computing Report, Anthropic Publishes AI-Discovered Quasi-Polynomial Quantum Algorithm for Structured Lattices, 30 November 2026](https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/)
- [Scientific American, Anthropic AI challenges the math behind quantum-safe encryption, 30 November 2026](https://www.scientificamerican.com/article/anthropic-ai-challenges-the-math-behind-quantum-safe-encryption/)

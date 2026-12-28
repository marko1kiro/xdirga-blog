---
title: "HL-Nano Lite, Model AI 64M Gratis yang Jujur Skornya"
seoTitle: "HL-Nano Lite, Model AI 64M Gratis yang Jujur Skornya"
seoDescription: "Happy Lite merilis HL-Nano Lite, model AI 63,98 juta parameter berbobot terbuka Apache 2.0 yang jalan offline. Skornya kecil dan dicetak apa adanya."
description: "Happy Lite merilis HL-Nano Lite, model AI 63,98 juta parameter berbobot terbuka Apache 2.0 yang jalan offline. Skornya kecil dan dicetak apa adanya."
category: berita
tags: ["hl-nano lite", "happy lite", "model ai kecil", "open weight", "apache 2.0"]
author: xdirga
publishedAt: 2026-12-28T17:05:00+07:00
status: published
featured: false
trending: false
cover: /covers/hl-nano-lite-model-ai-64m-gratis-offline.jpg
coverAlt: "Ilustrasi abstrak keping mungil bercahaya di atas latar teal gelap dengan aliran cahaya magenta cyan, tanpa teks dan tanpa karakter"
---

Angka paling berani di kartu model HL-Nano Lite justru angka nol. Nol itu dicetak terang terangan di tabel evaluasi resmi pembuatnya, bukan disembunyikan di catatan kaki. Happy Lite merilis model mungil mereka lengkap dengan bukti bahwa kemampuannya masih sangat terbatas.

HL-Nano Lite muncul di Hugging Face pada 27 Desember 2026 waktu UTC, atau 28 Desember 2026 pukul 02.02 WIB menurut cap waktu kartu model resminya. Ini tingkat publik pertama dari keluarga open weight HL-Nano, dirilis Happy Lite di bawah lisensi Apache 2.0. Artinya kata gratis di sini punya makna yang jelas. Bobot modelnya bisa lo unduh dan pakai di bawah lisensi itu, bukan layanan chat gratis dan bukan aplikasi siap pakai yang tinggal lo buka.

## Nol dari 257 Itu Maksudnya Apa

Fokus model ini sempit sejak awal. Happy Lite menyebutnya model bahasa ringkas yang dilatih dari nol untuk pembuatan kode Python dan penalaran matematika langkah demi langkah yang ringkas. Pembuatnya juga menyatakan tidak ada distilasi dan tidak ada kloning bobot dari model yang lebih besar. Klaim itu penting karena skornya memang harus dibaca sebagai hasil model kecil yang berdiri sendiri, bukan potongan model raksasa.

Tabel di bawah ini merangkum skor yang dilaporkan pembuatnya sendiri di kartu model. Semua angka ini klaim pembuat dan belum direproduksi independen oleh pihak ketiga, jadi perlakukan sebagai laporan sepihak yang masih menunggu pengujian ulang.

| Tolok ukur | Checkpoint dasar | Sesudah penyetelan instruksi |
| --- | --- | --- |
| HumanEval, 164 soal | 0,61 persen atau 1 dari 164 | 4,88 persen atau 8 dari 164 |
| GSM8K, 250 soal | 0,80 persen atau 2 dari 250 | 2,40 persen atau 6 dari 250 |
| MBPP-sanitized, 257 soal | 0,00 persen atau 0 dari 257 | 0,00 persen atau 0 dari 257 |
| WikiText-2, perplexity | 45,82 | 67,54 |

Penyetelan instruksi memang mengangkat HumanEval dari 1 soal benar menjadi 8 soal benar dan GSM8K dari 2 menjadi 6. Kenaikan itu nyata di atas kertas, tetapi hasil akhirnya tetap kecil. MBPP bahkan tidak bergerak sama sekali dan tetap nol dari 257 soal. Perplexity WikiText-2 juga memburuk dari 45,82 menjadi 67,54 sesudah penyetelan, dan angka yang memburuk itu tetap dicetak apa adanya. Pembuatnya menyatakan evaluasi memakai greedy decoding pada set uji yang didekontaminasi dan skor dilaporkan tanpa memilih milih hasil terbaik. Lagi lagi, itu klaim pembuat yang belum direproduksi independen.

Sumber independen yang meliput rilis ini sampai pada kesimpulan sejalan. Angka angka itu dinilai belum cukup bukti untuk pembuatan kode atau bantuan matematika yang bisa diandalkan. Kegunaan nyatanya disebut sebagai artefak yang bisa diperiksa untuk pengajaran dan studi model kecil.

## Sekecil Apa Sih 35 MB Itu

Jumlah parameternya 63,98 juta, tepatnya 63.982.080 parameter unik dengan embedding yang diikat. Ukuran bobotnya sekitar 35 MB pada kuantisasi 4 bit, 128 MB pada FP16, dan 244 MB pada FP32. Repositorinya berisi checkpoint hasil penyetelan instruksi beserta tokenizer, konfigurasi, kode model, berkas evaluasi, dan grafik rilis. Sesudah sekali unduh, inferensinya berjalan 100 persen offline menurut kartu modelnya. Buat lo yang ingin bereksperimen tanpa mengirim apa pun ke server orang, janji offline itu daya tarik utamanya.

Isi dapurnya juga dibuka. Arsitekturnya 16 layer dengan d_model 512, SwiGLU FFN 1408, grouped query attention berisi 8 head query dan 4 head key value, RoPE, serta Pre RMSNorm. Konteksnya 2.048 token dan kosakatanya 32.768 dengan tokenizer HL-Code-Tokenizer-32K yang dibundel lokal. Bahasanya hanya Inggris dan Python, jadi jangan berharap dia fasih Bahasa Indonesia.

Latihannya dimulai dari sekitar 3,3 miliar token teks web edukasi publik, buku teks sintetis, kode, dan matematika. Dataset yang disebut pembuatnya antara lain FineWeb-Edu, Cosmopedia-v2, CodeParrot-clean, dan FineMath-4+. Penyetelan lanjutannya memakai contoh coding Python, penalaran matematika, mengikuti instruksi, dan keamanan dari OpenCoder, GSM8K train, NuminaMath-CoT, dan SmolTalk. Ada juga checkpoint dasar terpisah bernama HL-Nano-Lite-Base buat lo yang mau menyetel sendiri. Dua tingkat keluarga yang lebih besar belum tersedia. HL-Nano Plus berisi 138,44 juta parameter dan masih dilatih, sedangkan HL-Nano Max berisi 304,1 juta parameter dan masih direncanakan.

## Kenapa Skor Sekecil Ini Masuk Akal

Bacaan gue sederhana saja. Model 63,98 juta parameter yang dilatih dari nol pada sekitar 3,3 miliar token memang tidak punya banyak ruang untuk menghafal pola kode dan matematika sekaligus. Konteks 2.048 token juga membatasi seberapa panjang soal dan jawaban yang bisa dia pegang dalam satu tarikan napas. Dengan bahan sesempit itu, menyelesaikan 8 dari 164 soal HumanEval terasa lebih masuk akal daripada skor dua digit yang biasanya dipamerkan model jauh lebih besar.

Perplexity yang memburuk sesudah penyetelan juga memberi petunjuk jujur. Model yang digeser agar mengikuti instruksi bisa kehilangan sebagian kelancaran bahasa umumnya, dan kartu modelnya membingkai pergeseran itu sebagai hal yang memang diharapkan dari penyelarasan. Lo bisa melihat sendiri harga yang dibayar model sekecil ini setiap kali dia diajari perilaku baru.

Pembuatnya pun tidak menjual mimpi. Mereka memperingatkan model ini bukan pengganti model chat frontier dan bisa berhalusinasi pada trivia faktual atau keliru pada tugas kompleks. Keluaran prosa panjangnya bisa berputar putar pada greedy decoding, dengan saran repetition penalty 1,08 sampai 1,15 dari kartu modelnya. Penyetelan keamanannya juga belum diperkeras terhadap prompt adversarial. Semua peringatan itu datang dari pembuatnya sendiri, bukan dari pengulas yang sedang mencari celah.

## Cara Mengunduh dan Menjalankannya Sendiri

Gratis di sini berarti lo mengambil bobotnya dari repositori resmi lalu menjalankannya di mesin lo sendiri. Menjalankannya butuh Python dan PyTorch sesuai quickstart resmi di kartu model. Kartu modelnya tidak menyebut kebutuhan RAM atau VRAM minimum, jadi gue tidak akan mengarang klaim bahwa model ini pasti jalan di perangkat tertentu. Yang tertulis hanya inferensi lokal yang ringan, offline sesudah unduh, dan quickstart yang memakai CUDA bila tersedia lalu jatuh ke CPU bila tidak ada.

Baris penentu perangkat dari quickstart resmi itu persis seperti ini, dikutip dari kartu model Happy Lite di Hugging Face.

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
```

Satu baris itu merangkum cara pakainya. Ada GPU yang cocok, dia memakainya. Tidak ada, dia tetap mencoba jalan di CPU. Selebihnya urusan lo menyiapkan lingkungan Python sendiri. Kalau lo lebih suka jalur yang sudah jadi aplikasi, [Ollama buat menjalankan AI gratis di laptop sendiri](/artikel/ollama-jalankan-ai-gratis-di-laptop-sendiri/) jauh lebih ramah buat pemula, dan [Hugging Face Spaces buat mencoba ribuan model AI gratis dari browser](/artikel/hugging-face-spaces-coba-ribuan-model-ai-gratis/) cocok kalau lo belum mau memasang apa pun.

## Lo Cocok Memakai Ini Kalau

Penggunaan yang dimaksudkan pembuatnya cukup spesifik. Prototipe asisten kode lokal atau offline, eksperimen penalaran ringkas, riset edukasi, dan benchmarking arsitektur di bawah 100 juta parameter. Kalau lo sedang belajar cara model bahasa bekerja, ukuran 35 MB pada kuantisasi 4 bit dan lisensi Apache 2.0 membuat bahan belajarnya gampang diambil dan dibongkar. Buat pembanding yang lebih besar, lo bisa lihat [MiniCo M2, model AI 1,7B gratis buat laptop](/artikel/minico-m2-model-ai-1-7b-gratis-laptop/) yang pernah gue bahas sebelumnya.

Di situlah skor nol tadi berubah jadi undangan. Karena semua berkas evaluasinya ikut dirilis, lo tidak harus percaya begitu saja pada tabel di atas. Lo bisa menguji sendiri dan melihat apakah 8 dari 164 itu bertahan di mesin lo. Buat bahan ajar dan riset model kecil, kemampuan memeriksa ulang seperti itu jauh lebih berharga daripada skor tinggi yang tidak bisa lo sentuh.

## Kapan Sebaiknya Lo Lewati Saja

Lewati model ini kalau lo mencari pengganti chatbot harian atau asisten coding yang bisa diandalkan buat kerjaan sungguhan. Skor MBPP nol dari 257 dan HumanEval 8 dari 164 sudah menjawabnya tanpa perlu gue tambahi. Lewati juga kalau kebutuhan lo berbahasa Indonesia, karena bahasanya hanya Inggris dan Python. Dan jangan pasang dia menghadap pengguna umum dengan harapan keamanan yang matang, sebab pembuatnya sendiri bilang penyetelan keamanannya belum diperkeras terhadap prompt adversarial.

Saran gue buat lo yang penasaran cukup satu eksperimen kecil sore ini. Unduh bobotnya dari repositori resmi, jalankan satu soal Python sederhana dan satu soal matematika pendek, lalu catat persis di mana jawabannya patah. Catatan patahnya itu pelajaran sebenarnya dari HL-Nano Lite. Model sekecil ini mengajarkan batas model bahasa dengan cara yang tidak bisa diajarkan model raksasa yang jawabannya selalu terdengar meyakinkan.

## Sumber

- [Kartu model resmi HL-Nano Lite di Hugging Face](https://huggingface.co/HappyLite1/HL-Nano-Lite)
- [Liputan independen soal rilis HL-Nano Lite](https://alfw.ai/article/hl-nano-lite-64m-zero-mbpp/)

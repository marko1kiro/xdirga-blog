#!/usr/bin/env python3
"""Watermark cover blog XDIRGA.

Pipeline gambar cover (aturan durable, 2026-11-14):
  1. Generate gambar hero 16:9 via media.generate_image (TANPA teks/logo/watermark).
  2. Script ini: resize ke 1280x720 + watermark kecil "XDIRGA BLOG"
     pojok kanan bawah (putih + bayangan gelap halus).
  3. Simpan sebagai JPG kualitas 82 ke public/covers/<slug>.jpg,
     lalu set frontmatter `cover` artikel ke path itu.

Jalankan: python3 scripts/watermark-covers.py
Input : ~/workspace/xdirga-blog-covers-raw/media-generation-*.jpg
Output: public/covers/<slug>.jpg
"""
import glob
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAW_DIR = os.path.expanduser("~/workspace/xdirga-blog-covers-raw")
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public", "covers")
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
TEXT = "XDIRGA BLOG"
TARGET_W, TARGET_H = 1280, 720
QUALITY = 82

SLUGS = [
    "manus-free-300-kredit-sehari",
    "7-api-llm-gratis-tanpa-tanggal-berakhir",
    "apa-itu-agen-ai",
    "cara-kerja-rss",
    "cara-menulis-catatan-belajar",
    "layanan-ai-gratis-makin-ketat",
    "lima-kebiasaan-kerja-rapi",
    "memilih-model-ai-gratis",
    "rutinitas-pagi-sebelum-buka-laptop",
    "catatan-draft-contoh",
    "chatgpt-vs-gemini-vs-claude-gratis",
    "gemini-gratis-2026-flash-lite",
    "cara-pakai-ai-gratis-untuk-kerja",
    "ai-gambar-gratis-leonardo-canva-gemini",
    "voiceover-musik-ai-gratis-elevenlabs-suno",
    "ai-coding-gratis-copilot-cursor-codex",
    "prompt-ai-pemula-siap-pakai",
    "ai-gratis-content-creator",
    "aman-pakai-ai-gratis-data-jangan-upload",
    "ai-gratis-umkm-pelajar-rencana-7-hari",
    "gemini-google-wallet",
    "cloudflare-kitesurf-open-source",
    "ling-3-2-flash-gratis-openrouter",
    "chatgpt-wallet-agen-ai-bisa-bayar",
    "ngatur-waktu-layar-hp-android-iphone",
    "cara-cek-jawaban-ai-halusinasi-klaim-per-klaim",
    "ollama-jalankan-ai-gratis-di-laptop-sendiri",
    "rangkum-pdf-materi-belajar-notebooklm-gratis",
    "italia-denda-meta-805-juta-euro-galeri-facebook",
    "6-update-ai-pocket-tts-kimi-k3",
    "jualan-di-whatsapp-business-gratis-katalog-umkm",
    "foto-lama-jadi-kinclong-edit-gratis-ai-google-photos",
    "qwen4-max",
    "aplikasi-kasir-gratis-umkm-pawoon-kasir-pintar-qasir-loyverse",
    "cara-bedain-gambar-ai-deepfake",
    "elevenlabs-akuisisi-kotoba-voice-ai-jepang",
    "bikin-presentasi-rapi-gamma-gratis",
    "gpt-6-2-astra-sol-openai",
    "transkripsi-rekaman-jadi-teks-gratis-pakai-whisper",
    "gemini-4-neon-model-baru-google",
    "belajar-bahasa-asing-gratis-duolingo",
    "anthropic-ipo-nasdaq-terbesar-sejarah",
    "bikin-invoice-gratis-paper-id-freelancer-umkm",
    "thinking-machines-inkling-2-mini-model-ai-gratis-jalan-di-laptop",
    "token-context-window-kenapa-chat-ai-tiba-tiba-lupa",
    "chatgpt-down-3-setengah-jam-75-persen-gagal",
    "ngetik-tanpa-keyboard-voice-typing-google-docs-gratis",
    "openai-perplexity-and-intelligence-batas-pretraining-ai",
    "hugging-face-spaces-coba-ribuan-model-ai-gratis",
    "claude-ship-anthropic-review-perbaiki-setujui-pull-request",
    "traveling-tanpa-sinyal-peta-terjemahan-offline",
    "google-workspace-mcp-servers-cli-ga",
    "email-marketing-gratis-toko-online-brevo-mailerlite-sender",
    "nvidia-nemotron-image-30b-a3b",
    "password-manager-gratis-hp-passkey-2fa-30-menit",
    "deepl-aure-v2-terjemahan-suara-langsung",
    "otomatisasi-tugas-berulang-tanpa-coding-zapier-gratis",
    "liquid-ai-d1-3-ultra-model-keputusan-teratas",
    "hosting-website-gratis-cloudflare-workers-pages",
    "openai-balas-gugat-apple-rahasia-dagang-pemasok",
    "nonton-film-gratis-legal-tanpa-langganan-tanpa-bajakan",
    "google-akun-diblokir-false-positive-sms-verifikasi",
    "ubtech-walker-s3-humanoid-pabrik",
    "google-business-profile-daftarkan-toko-di-google-maps-gratis",
    "anthropic-tunda-pretraining-openai-batas-superintelligence",
    "anthropic-claude-celah-enkripsi-kuantum-ml-kem-ml-dsa",
    "gambar-ai-gratis-boleh-dipakai-jualan-cek-lisensi",
    "sakana-ai-app-aplikasi-mobile-gratis",
    "amazon-ergo-model-ai-open-weights-gratis",
    "bikin-formulir-survei-gratis-google-forms",
    "chatgpt-dots-plus-global",
    "meta-muse-charm",
    "n8n-self-hosted-automasi-kerja-gratis-tanpa-batas-eksekusi",
    "minimax-m4-model-flagship-baru",
    "flux-3-1-image",
    "qwen4-35b-a3b-model-open-weight-gratis-alibaba",
    "olahraga-di-rumah-gratis-aplikasi-tanpa-gym-tanpa-alat",
    "medgemma-2-model-ai-kesehatan-gratis-google",
    "jualan-di-tokopedia-dan-shopee-gratis-buka-toko-dari-nol",
    "chrome-tolak-sertifikat-p-256-15-maret-2027",
    "youtube-setop-bayar-lagu-ai-uang-langganan",
    "belajar-coding-gratis-dari-nol-jalur-bisa-diikuti-sampai-bisa",
    "coba-ai-berat-gratis-pakai-gpu-google-colab",
    "xiaomi-18-rilis-10-desember",
    "gmail-penuh-bersihin-15-gb-gratis-tanpa-hapus-yang-penting",
    "interoperable-context-openai-nvidia-microsoft-notion",
    "spirit-v18-model-robot-open-source",
    "baca-buku-digital-gratis-legal-hp-ipusnas-gutenberg",
    "nothing-ear-note-earbuds-case-perekam-rapat-ai",
    "nano-banana-3-model-gambar-google-gemini",
    "terima-bayar-pakai-qris-warung-bisa-terima-semua-e-wallet",
    "hp-amplify-elitepad-wolf-for-ai",
    "black-forest-labs-akuisisi-mimic-robotics",
    "cari-jurnal-gratis-tugas-kuliah-google-scholar-core",
    "proton-lumo-code-agen-coding-ai-open-source-terminal",
    "gemini-transcribe-1-rekaman-8-jam-jadi-teks",
    "edit-video-gratis-davinci-resolve-tanpa-langganan",
    "gpt-6-3-astra-openai-bisa-dengar-dan-lihat-video",
    "perplexity-decider-masuk-nvidia-nim-endpoint-gratis",
    "scan-ktp-dokumen-pakai-hp-gratis-tanpa-aplikasi-tambahan",
    "gemini-live-bisa-ngetik-sambil-ngobrol",
    "github-copilot-decision-models-32-pertanyaan",
    "meditasi-tidur-gratis-insight-timer",
    "openai-12-manuskrip-matematika-riemann-abc",
    "minico-m2-model-ai-1-7b-gratis-laptop",
    "satu-link-bio-jualan-gratis-linktree",
    "agen-gemini-gratis-google-belum-indonesia",
    "sakana-code-open-source-fugu-max-v2",
    "belajar-matematika-sains-gratis-khan-academy-bahasa-indonesia",
    "nvidia-nemotron-3-5-decision-open-weight-gratis",
    "google-lyria-4-model-musik-ai-edit-per-bagian",
    "blender-gratis-model-3d-animasi-tanpa-langganan",
    "gemini-live-duplex-1-bisa-nyela-sambil-lihat-kamera",
    "perplexity-hydra-1-flash-model-riset-open-weight",
    "hp-hilang-bisa-dilacak-find-hub-find-my",
    "mistral-5-nano-flash-open-weight-satu-gpu",
    "raycast-agents-gratis-mac-claude-chatgpt",
    "catat-lari-sepeda-gratis-strava-tanpa-smartwatch",
    "tiktok-didenda-ue-1-91-miliar-euro-infinite-scroll",
    "gemini-helium-google-model-cepat-irit-token",
    "daftar-npwp-online-lewat-coretax-freelancer-usaha-kecil",
    "muse-glimmer-1-5-model-ai-open-weight-gratis-meta",
    "intellect-4-gratis-openrouter-model-284b-lisensi-mit",
    "hafalan-nempel-lebih-lama-pakai-anki-flashcard-gratis",
    "antigravity-remote-agents-gratis-google-cloud",
    "capyrun-aplikasi-ai-lokal-gratis-tanpa-coding",
    "rekam-layar-live-streaming-gratis-obs-studio",
    "claude-sonnet-5-6-default-gratis-opus-5-6",
    "kimi-k3-2-flash-model-cepat-konteks-1-juta-token",
    "kuota-cepat-habis-cek-aplikasi-paling-boros-penghemat-data",
    "zonos3-small-model-audio-open-weight-apache-2-0",
    "neutts-mini-1-tts-gratis-di-hp-tanpa-gpu",
    "catat-kalori-gratis-myfitnesspal-tanpa-nebak",
    "glm-5-4-open-weight-780-gb-loop-transformer",
    "devin-gratis-30-hari-pakai-paket-chatgpt",
    "daftar-nib-gratis-lewat-oss-legalitas-usaha-kecil",
    "hy4-1-flash-open-weight-220b-aktif-12b",
    "llm-jp-4-2-8b-gratis-lewati-model-33b",
    "zotero-gratis-kelola-referensi-skripsi-daftar-pustaka-otomatis",
    "ling-3-3-flash-open-weight-560b-lisensi-mit",
    "deepseek-search-api-bisa-cari-gambar",
    "edit-audio-gratis-audacity-potong-rekaman-hilangkan-noise",
    "vllm-0-36-0-rilis-1055-commit-qwen4-moe",
    "mcp-server-git-bocorkan-token-lewat-pesan-error",
    "kompres-gabung-pdf-gratis-ilovepdf-tanpa-install",
    "eta-rl-27b-model-robot-tanpa-demo-manusia",
    "hl-nano-lite-model-ai-64m-gratis-offline",
    "cari-jalur-hiking-lari-alam-gratis-alltrails",
    "duo-1-2-video-call-ai-tiga-jam-delapan-gpu",
    "jadwalkan-posting-instagram-facebook-gratis-meta-business-suite",
    "minicpm-o-5-5-open-weight-35b-dengar-lihat-bicara",
    "kode-gemini-4-hydrogen-carbon-dicuri-pas-natal",
    "buku-teks-kuliah-gratis-openstax",
    "qwen-image-3-5-edit-seratus-kali-tanpa-berubah-sendiri",
    "qwen-audio-4-dengar-sambil-bicara-transkripsi-153-bahasa",
    "libreoffice-gratis-pengganti-microsoft-office",
    "river-1-base-model-open-weight-2-66t-empat-orang",
    "inpherio-live-ai-lokal-iphone-model-80b-offline",
    "google-lens-foto-tulisan-asing-terjemahkan-cari-produk",
    "grok-5-beta-model-1-8t-looped-transformer",
    "arcee-neo-flash-lite-base-open-weight-426b",
]


def slug_for(path):
    stem = os.path.basename(path)
    assert stem.startswith("media-generation-"), stem
    rest = stem[len("media-generation-"):]
    for slug in SLUGS:
        if rest.startswith(slug) or slug.startswith(rest.split("-0-")[0]):
            return slug
    raise ValueError(f"tidak ada slug yang cocok untuk {stem}")


def watermark(im):
    """Tambah watermark kecil pojok kanan bawah, putih + bayangan halus."""
    w, h = im.size
    font_size = max(20, round(w * 0.024))  # tinggi huruf ~2,4% lebar gambar
    font = ImageFont.truetype(FONT_PATH, font_size)
    pad_right, pad_bottom = 28, 24

    # Lapisan bayangan: teks hitam blur, lalu teks putih di atasnya.
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    bbox = d.textbbox((0, 0), TEXT, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = w - pad_right - tw
    y = h - pad_bottom - th
    d.text((x + 2, y + 2), TEXT, font=font, fill=(0, 0, 0, 160))
    overlay = overlay.filter(ImageFilter.GaussianBlur(2))
    d = ImageDraw.Draw(overlay)
    d.text((x, y), TEXT, font=font, fill=(255, 255, 255, 235))
    return Image.alpha_composite(im.convert("RGBA"), overlay).convert("RGB")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = sorted(glob.glob(os.path.join(RAW_DIR, "media-generation-*.jpg")))
    if not files:
        print(f"tidak ada file raw di {RAW_DIR}")
        return 1
    done = []
    for path in files:
        slug = slug_for(path)
        im = Image.open(path).convert("RGB")
        # Center-crop ke 16:9 lalu resize ke 1280x720.
        sw, sh = im.size
        target_ratio = TARGET_W / TARGET_H
        if sw / sh > target_ratio:
            nw = int(sh * target_ratio)
            im = im.crop(((sw - nw) // 2, 0, (sw - nw) // 2 + nw, sh))
        else:
            nh = int(sw / target_ratio)
            im = im.crop((0, (sh - nh) // 2, sw, (sh - nh) // 2 + nh))
        im = im.resize((TARGET_W, TARGET_H), Image.LANCZOS)
        im = watermark(im)
        out = os.path.join(OUT_DIR, f"{slug}.jpg")
        im.save(out, "JPEG", quality=QUALITY, optimize=True)
        done.append((slug, os.path.getsize(out)))
    for slug, size in done:
        print(f"{slug}.jpg  {size // 1024} KB")
    print(f"OK: {len(done)} cover ditulis ke {OUT_DIR}")
    missing = [s for s in SLUGS if s not in {d[0] for d in done}]
    if missing:
        print(f"PERINGATAN: slug tanpa gambar: {missing}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

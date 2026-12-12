export const SITE = {
  name: 'XDIRGA BLOG',
  shortName: 'XDIRGA',
  tagline: 'Tempat menemukan informasi bermanfaat, sudut pandang segar, dan pengetahuan praktis.',
  description:
    'XDIRGA BLOG adalah publikasi digital independen berisi berita, teknologi, gaya hidup, edukasi, tips, dan bisnis. Ditulis mengalir, dari hal yang dicoba sendiri.',
  url: 'https://xdirga.xyz',
  locale: 'id-ID',
  language: 'id',
  author: 'Marko',
  // Gambar sosial default (1280x720) untuk halaman non-artikel.
  // Artikel tetap memakai cover masing-masing.
  socialImage: '/og-default.jpg',
} as const;

export const NAV_STATIC = [
  { label: 'Beranda', href: '/' },
  { label: 'Tentang', href: '/tentang/' },
  { label: 'Cari', href: '/search/' },
] as const;

export const FOOTER_STATIC = [
  { label: 'Privacy', href: '/privasi/' },
  { label: 'Terms', href: '/syarat/' },
  { label: 'Sitemap', href: '/sitemap/' },
  { label: 'About', href: '/tentang/' },
] as const;

export const PAGE_SIZE = 3;

// Arsip semua artikel (/artikel/) memakai halaman lebih besar dari arsip
// kategori/tag/author supaya jumlah halamannya masuk akal (98 artikel =
// 11 halaman, bukan 33).
export const ARTICLE_ARCHIVE_PAGE_SIZE = 9;

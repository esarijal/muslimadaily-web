# muslimadaily-web

Situs publik aplikasi **MuslimaDaily** (Hensatekno): beranda, kebijakan privasi, dan syarat penggunaan,
dalam Bahasa Indonesia dan English. Dipakai untuk verifikasi layar persetujuan OAuth Google dan halaman
toko aplikasi. Alamat tujuan: **https://muslimadaily.hensatekno.com**

HTML/CSS statis biasa: tanpa JavaScript, tanpa analitik atau pelacak, tanpa sumber luar (huruf memakai
font sistem perangkat, bukan Google Fonts).

## Isi

| Berkas | Isi |
|---|---|
| `index.html` | Beranda dwibahasa (ID, lalu bagian `#en`) |
| `privasi.html`, `privacy.html` | Kebijakan privasi ID / EN |
| `syarat.html`, `terms.html` | Syarat penggunaan ID / EN |
| `app-content/privacy_id.json`, `privacy_en.json` | Teks kebijakan privasi yang sama untuk ditampilkan aplikasi secara offline: array `{"title", "body"}`; paragraf dipisah `\n\n`, butir diawali `• ` |
| `404.html`, `robots.txt`, `CNAME`, `style.css`, `img/` | Pendukung |
| `tools/content.py` | **Sumber teks** kebijakan privasi dan syarat (ID + EN) |
| `tools/build.py` | Menulis ulang keempat halaman dokumen dan kedua JSON dari `content.py` |

## Mengubah teks

Jangan sunting `privasi.html`, `privacy.html`, `syarat.html`, `terms.html`, atau `app-content/*.json`
langsung. Ubah `tools/content.py`, lalu jalankan (Python 3, hanya pustaka standar):

```sh
python3 tools/build.py
```

Dengan begitu halaman web dan JSON untuk aplikasi selalu sama isinya. `index.html` dan `404.html`
disunting langsung.

## Wajib sebelum terbit: isi email kontak

Semua halaman memakai placeholder `[EMAIL KONTAK]`. Ganti di `tools/content.py` (konstanta `CONTACT`),
jalankan `python3 tools/build.py`, lalu pastikan tidak ada yang tersisa:

```sh
grep -rn "EMAIL KONTAK" . --exclude-dir=.git
```

Google mewajibkan kebijakan privasi memuat kontak yang aktif.

## Menerbitkan di GitHub Pages (langkah pemilik)

1. Buat repo **publik** baru di GitHub, misalnya `muslimadaily-web` (Pages gratis butuh repo publik).
2. Hubungkan dan push repo lokal ini:
   ```sh
   git remote add origin git@github.com:<github-user>/muslimadaily-web.git
   git push -u origin main
   ```
3. Di GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch**, pilih branch
   `main` dan folder `/ (root)`, lalu **Save**.
4. Masih di **Settings → Pages**, kolom **Custom domain** seharusnya sudah terisi
   `muslimadaily.hensatekno.com` dari berkas `CNAME`. Kalau kosong, isi lalu **Save**.
5. Di pengelola DNS domain `hensatekno.com`, tambahkan record:

   | Tipe | Nama/Host | Nilai |
   |---|---|---|
   | `CNAME` | `muslimadaily` | `<github-user>.github.io` |

   (Tanpa nama repo di nilai. Kalau DNS memakai proxy, misalnya Cloudflare, matikan proxy/oranye untuk
   record ini supaya GitHub bisa menerbitkan sertifikat HTTPS.)
6. Tunggu DNS menyebar dan pemeriksaan DNS di **Settings → Pages** berhasil, lalu centang
   **Enforce HTTPS** (bisa perlu menunggu sertifikat terbit, biasanya beberapa menit sampai sejam).
7. Disarankan: verifikasi domain `hensatekno.com` di **Settings (akun) → Pages → Verified domains**
   agar subdomain tidak bisa diklaim repo lain.
8. Cek: https://muslimadaily.hensatekno.com, `/privasi.html`, `/privacy.html`, `/syarat.html`,
   `/terms.html`, dan halaman acak (harus tampil 404 MuslimaDaily).

## Untuk layar persetujuan OAuth Google

- Application home page: `https://muslimadaily.hensatekno.com/`
- Privacy policy: `https://muslimadaily.hensatekno.com/privacy.html` (versi ID: `/privasi.html`)
- Terms of service: `https://muslimadaily.hensatekno.com/terms.html` (versi ID: `/syarat.html`)
- Authorized domain: `hensatekno.com` (verifikasi kepemilikan lewat Google Search Console)

Kebijakan privasi sudah memuat pernyataan Limited Use Google API dan tautan ke
Google API Services User Data Policy.

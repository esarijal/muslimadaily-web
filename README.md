# muslimadaily-web

Situs publik aplikasi **MuslimaDaily** (PT Hensa Teknologi Berkah / Hensatekno): beranda, kebijakan privasi, dan syarat penggunaan,
dalam Bahasa Indonesia dan English. Dipakai untuk verifikasi layar persetujuan OAuth Google dan halaman
toko aplikasi. Alamat tujuan: **https://muslimadaily.web.id**

HTML/CSS statis biasa: tanpa JavaScript, tanpa analitik atau pelacak, tanpa sumber luar (huruf memakai
font sistem perangkat, bukan Google Fonts).

## Isi

| Berkas | Isi |
|---|---|
| `index.html`, `en.html` | Beranda ID / EN (disunting langsung; jaga keduanya tetap sejajar) |
| `img/shots/`, `img/muslimah.webp` | Tangkapan layar aplikasi (dipotong dari aset Play Store) dan ilustrasi beranda |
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

Dengan begitu halaman web dan JSON untuk aplikasi selalu sama isinya. `index.html`, `en.html`, dan
`404.html` disunting langsung.

## Email kontak

Email kontak di semua halaman: `halo@muslimadaily.web.id` (konstanta `CONTACT` di `tools/content.py`).
Setelah mengubahnya, jalankan `python3 tools/build.py`. Google mewajibkan kebijakan privasi memuat
kontak yang aktif, jadi pastikan kotak surat ini benar-benar menerima email (record MX di DNS).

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
   `muslimadaily.web.id` dari berkas `CNAME`. Kalau kosong, isi lalu **Save**.
5. Di pengelola DNS domain `muslimadaily.web.id`, tambahkan record. `muslimadaily.web.id` adalah
   **domain apex** (`web.id` hanya sufiks), jadi `CNAME` tidak bisa dipasang di apex. Pakai record A dan
   AAAA ke IP GitHub Pages:

   | Tipe | Nama/Host | Nilai |
   |---|---|---|
   | `A` | `@` | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |
   | `AAAA` | `@` | `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153` |
   | `CNAME` | `www` | `<github-user>.github.io` (disarankan; GitHub mengalihkan `www` ke apex) |

   Atau, bila pengelola DNS mendukung, record `ALIAS`/`ANAME` dari `@` ke `<github-user>.github.io`
   sebagai ganti A/AAAA. **Cek di pengelola DNS** dan cocokkan IP dengan dokumentasi GitHub Pages terbaru
   ("Managing a custom domain"). Jangan hapus record MX/TXT untuk email dan verifikasi. Kalau DNS memakai
   proxy, misalnya Cloudflare, matikan proxy/oranye untuk record ini supaya GitHub bisa menerbitkan
   sertifikat HTTPS.
6. Tunggu DNS menyebar dan pemeriksaan DNS di **Settings → Pages** berhasil, lalu centang
   **Enforce HTTPS** (bisa perlu menunggu sertifikat terbit, biasanya beberapa menit sampai sejam).
7. Disarankan: verifikasi domain `muslimadaily.web.id` di **Settings (akun) → Pages → Verified domains**
   agar domain tidak bisa diklaim repo lain.
8. Cek: https://muslimadaily.web.id, `/privasi.html`, `/privacy.html`, `/syarat.html`,
   `/terms.html`, dan halaman acak (harus tampil 404 MuslimaDaily).

## Untuk layar persetujuan OAuth Google

- Application home page: `https://muslimadaily.web.id/`
- Privacy policy: `https://muslimadaily.web.id/privacy.html` (versi ID: `/privasi.html`)
- Terms of service: `https://muslimadaily.web.id/terms.html` (versi ID: `/syarat.html`)
- Authorized domain: `muslimadaily.web.id` (`web.id` adalah sufiks domain Indonesia; verifikasi
  kepemilikan `muslimadaily.web.id` lewat Google Search Console)

Kebijakan privasi sudah memuat pernyataan Limited Use Google API dan tautan ke
Google API Services User Data Policy.

# -*- coding: utf-8 -*-
"""Isi kebijakan privasi dan syarat penggunaan MuslimaDaily (ID + EN).

Satu-satunya sumber teks. Setelah mengubah berkas ini, jalankan
`python3 tools/build.py` untuk menulis ulang privasi.html, privacy.html,
syarat.html, terms.html, dan app-content/privacy_*.json.

Format body: paragraf dipisah "\n\n"; baris butir diawali "• ".
"""

EFFECTIVE_ID = "3 Desember 2026"
EFFECTIVE_EN = "3 December 2026"
TERMS_EFFECTIVE_ID = "28 November 2026"
TERMS_EFFECTIVE_EN = "28 November 2026"
CONTACT = "halo@muslimadaily.web.id"
GOOGLE_POLICY_URL = "https://developers.google.com/terms/api-services-user-data-policy"

GOOGLE_STATEMENT_EN = (
    "MuslimaDaily's use and transfer to any other app of information received "
    "from Google APIs will adhere to the Google API Services User Data Policy, "
    "including the Limited Use requirements."
)

# ---------------------------------------------------------------------------
# Kebijakan privasi — Bahasa Indonesia
# ---------------------------------------------------------------------------
PRIVACY_ID = [
    {
        "title": "Ringkasan",
        "body": (
            "MuslimaDaily adalah aplikasi gratis tanpa iklan untuk membantu muslimah mencatat qada salat dan puasa, siklus haid dan nifas, jadwal salat, dan kalender hijriah.\n\n"
            "Intinya:\n"
            "• Tidak ada akun. Kamu tidak perlu mendaftar, dan kami tidak punya server yang menyimpan catatanmu.\n"
            "• Catatan haid, qada, dan ibadahmu disimpan di HP kamu sendiri.\n"
            "• Catatan itu hanya keluar dari HP kalau kamu sendiri membuat cadangan ke penyimpanan milikmu (Google Drive, iCloud, atau berkas yang kamu pilih), atau lewat cadangan bawaan HP (Auto Backup Android/iCloud) kalau fitur itu aktif di HP kamu.\n"
            "• Tidak ada iklan, analitik, pelacakan, atau penjualan data.\n\n"
            "Beberapa fitur memang butuh internet, misalnya jadwal salat dan pengumuman. Semua koneksi itu kami jelaskan satu per satu di bawah, termasuk apa yang dikirim."
        ),
    },
    {
        "title": "Siapa kami",
        "body": (
            "MuslimaDaily dikembangkan oleh PT Hensa Teknologi Berkah (Hensatekno). Kebijakan ini berlaku untuk aplikasi MuslimaDaily di Android dan iOS, serta situs muslimadaily.web.id. Situs ini di-hosting GitHub Pages, yang mencatat alamat IP pengunjung untuk keperluan teknis. Situs ini tidak memakai cookie, analitik, atau pelacak.\n\n"
            "Kontak: " + CONTACT + "\n\n"
            "Berlaku sejak: " + EFFECTIVE_ID
        ),
    },
    {
        "title": "Daftar tunggu di situs",
        "body": (
            "Di situs ini kamu bisa mendaftar untuk dikabari saat MuslimaDaily tersedia di Google Play atau App Store. Ini terpisah dari aplikasi dan bersifat pilihan.\n\n"
            "• Yang disimpan: alamat email, pilihan Android atau iPhone, bahasa halaman, dan waktu pendaftaran.\n"
            "• Tempat penyimpanan: Google Cloud Firestore (bagian dari Firebase milik Google), di proyek Firebase kami. Hanya kami yang bisa membacanya.\n"
            "• Untuk apa: hanya untuk mengirim kabar bahwa aplikasi sudah tersedia. Tidak untuk iklan, tidak dijual, dan tidak dibagikan ke pihak lain.\n"
            "• Berapa lama: kami hapus setelah kabar itu terkirim, paling lambat 12 bulan setelah kamu mendaftar.\n"
            "• Mau dihapus lebih cepat? Kirim email ke " + CONTACT + " dari alamat yang kamu daftarkan.\n\n"
            "Email daftar tunggu tidak terhubung dengan aplikasi atau catatanmu di dalamnya."
        ),
    },
    {
        "title": "Data yang tersimpan di HP kamu",
        "body": (
            "Yang kamu catat di aplikasi disimpan di database di dalam HP kamu:\n"
            "• catatan haid dan nifas (termasuk jamnya);\n"
            "• jawaban konfirmasi salat, utang qada yang kamu isi atau hasil asisten perkiraan, catatan pembayaran qada, dan catatan fidyah;\n"
            "• pengaturan, misalnya bahasa, kota atau lokasi terakhir untuk jadwal salat, dan pengingat;\n"
            "• jadwal salat yang sudah diunduh, dan kotak masuk pengumuman.\n\n"
            "Kami (Hensatekno) tidak menerima, menyimpan, atau melihat data ini. Tidak ada akun pengguna dan tidak ada server kami yang menyimpan catatan pengguna."
        ),
    },
    {
        "title": "Koneksi internet yang dipakai aplikasi",
        "body": (
            "Ini daftar lengkap koneksi keluar dari aplikasi, untuk apa, dan apa yang dikirim:\n"
            "• Jadwal salat MyQuran (api.myquran.com): mengunduh daftar kota dan jadwal salat bulanan (jadwal Kemenag). Yang dikirim hanya ID kota, bukan koordinat.\n"
            "• Jadwal salat Aladhan (api.aladhan.com): dipakai di luar Indonesia kalau kotamu tidak cocok dengan daftar MyQuran, atau saat MyQuran gagal. Yang dikirim: koordinat yang dibulatkan ke dua angka desimal (kira-kira 1 km), bulan, tahun, dan metode hitung.\n"
            "• Nama kota dari lokasi: kalau kamu mengizinkan lokasi, aplikasi membaca lokasi perkiraan (akurasi rendah) lalu memakai layanan geocoding bawaan HP (milik Google di Android, milik Apple di iOS) untuk mengubah koordinat menjadi nama kota. Layanan bawaan itu bisa mengirim koordinat ke Google atau Apple. Kalau kamu tidak mengizinkan lokasi, kamu bisa memilih kota secara manual.\n"
            "• Berkas tanggal resmi (esarijal.github.io/muslimadailyrepo, di GitHub Pages): berkas JSON publik, diunduh dengan permintaan biasa tanpa data kamu. Isinya tanggal resmi awal Ramadan, Syawal, dan Dzulhijjah\n"
            "• Pengumuman lewat Firebase Cloud Messaging (Google): setiap kali aplikasi dibuka, HP kamu mendapat token FCM dan aplikasi berlangganan topik menurut bahasa dan platform (pengumuman atau pengumuman-en, serta android atau ios). Ini terjadi juga saat izin notifikasi tidak diberikan. Google memproses token ini untuk mengirim pengumuman. Isi pengumuman yang diterima disimpan di kotak masuk di HP kamu.\n"
            "• Google Drive (www.googleapis.com): hanya kalau kamu memilih cadangan ke Google Drive. Lihat bagian Cadangan.\n\n"
            "Seperti koneksi internet pada umumnya, server yang dihubungi menerima alamat IP dan info teknis dasar dari HP kamu. Data qada, haid, dan ibadahmu tidak pernah dikirim lewat koneksi di atas, kecuali berkas cadangan yang kamu kirim sendiri ke Google Drive. Aplikasi tidak memakai iklan, analitik, laporan crash, atau pelacak pihak ketiga."
        ),
    },
    {
        "title": "Cadangan",
        "body": (
            "Cadangan bersifat pilihan dan hanya dibuat saat kamu menekan “Cadangkan sekarang”. Isinya: catatan haid dan nifas, konfirmasi salat, utang qada, pembayaran, fidyah, dan pengaturan (termasuk kota atau lokasi tersimpan). Data kunci aplikasi tidak ikut.\n\n"
            "Tujuan cadangan yang bisa kamu pilih:\n"
            "• Google Drive: berkas disimpan di folder data aplikasi yang tersembunyi di akun Google milikmu. Aplikasi hanya meminta izin drive.appdata, jadi tidak bisa melihat berkas lain di Drive kamu, dan tidak membaca nama atau emailmu.\n"
            "• iCloud (khusus iPhone): berkas disimpan di ruang iCloud khusus aplikasi di akun Apple milikmu.\n"
            "• Berkas: kamu menyimpan atau membagikan berkas cadangan ke tempat yang kamu pilih sendiri.\n\n"
            "Supaya mudah dipakai, cadangan tidak dikunci dengan kata sandi tambahan. Berkasnya berupa JSON yang dimampatkan (.json.gz). Artinya, keamanannya bergantung pada akun Google atau Apple kamu, dan Google atau Apple sebagai penyedia penyimpanan secara teknis bisa membaca isinya. Berkas yang kamu simpan sendiri bisa dibaca siapa pun yang memegang berkas itu.\n\n"
            "Memulihkan cadangan akan mengganti data yang ada di HP dengan isi cadangan.\n\n"
            "Di luar fitur cadangan ini, cadangan bawaan HP (Auto Backup Android atau cadangan iCloud perangkat) bisa ikut menyimpan data aplikasi sesuai pengaturan HP kamu. PIN kunci aplikasi tidak ikut."
        ),
    },
    {
        "title": "Data dari Google API",
        "body": (
            "MuslimaDaily memakai Google API hanya untuk cadangan Google Drive, dengan izin drive.appdata. Izin ini dipakai semata untuk menyimpan, membaca, dan mengganti berkas cadangan MuslimaDaily di folder data aplikasi di Drive kamu. Kami tidak menerima berkas itu di server mana pun, tidak memakainya untuk iklan, tidak menjualnya, tidak meneruskannya ke pihak lain, dan tidak ada orang yang membaca isi cadanganmu.\n\n"
            + GOOGLE_STATEMENT_EN + "\n\n"
            "Artinya: penggunaan dan pemindahan informasi yang diterima MuslimaDaily dari Google API ke aplikasi lain akan mematuhi Kebijakan Data Pengguna Layanan Google API (Google API Services User Data Policy), termasuk persyaratan Penggunaan Terbatas (Limited Use).\n\n"
            "Kebijakan lengkap: " + GOOGLE_POLICY_URL
        ),
    },
    {
        "title": "Kunci aplikasi",
        "body": (
            "Kunci aplikasi (PIN atau biometrik) bersifat pilihan. PIN tidak disimpan apa adanya: yang disimpan hanya hasil hash-nya, di penyimpanan aman HP (Keychain di iOS, Keystore di Android). Sidik jari atau wajah diperiksa oleh sistem HP; aplikasi hanya menerima jawaban berhasil atau gagal.\n\n"
            "Data kunci tidak pernah dikirim ke mana pun dan tidak ikut dalam cadangan. Kunci melindungi tampilan aplikasi; data di HP tidak ikut dienkripsi olehnya."
        ),
    },
    {
        "title": "Izin di HP",
        "body": (
            "• Lokasi (pilihan): untuk memilih jadwal salat yang sesuai tempatmu. Tanpa izin ini, pilih kota secara manual.\n"
            "• Notifikasi (pilihan): untuk pengingat salat dan lainnya yang dijadwalkan di HP, serta pengumuman.\n"
            "• Face ID atau sidik jari (pilihan): hanya untuk membuka kunci aplikasi."
        ),
    },
    {
        "title": "Anak-anak",
        "body": (
            "MuslimaDaily ditujukan untuk muslimah yang sudah baligh dan tidak ditujukan untuk anak di bawah 13 tahun. Aplikasi tidak meminta nama, email, atau identitas siapa pun, dan kami tidak mengumpulkan data pribadi dari pengguna aplikasi, termasuk anak-anak. Satu-satunya data pribadi yang kami terima adalah email yang kamu daftarkan sendiri di daftar tunggu situs."
        ),
    },
    {
        "title": "Dasar pemrosesan dan hak-hakmu",
        "body": (
            "Bagian ini untuk kamu yang tinggal di Uni Eropa, Inggris, atau negara lain dengan aturan perlindungan data serupa, termasuk UU Pelindungan Data Pribadi di Indonesia.\n\n"
            "• Pengendali data: PT Hensa Teknologi Berkah, untuk koneksi yang dijelaskan di bagian Koneksi internet dan untuk email daftar tunggu di situs. Catatan haid, nifas, qada, dan ibadahmu tidak kami proses sama sekali, karena tidak pernah sampai ke kami.\n"
            "• Data kesehatan: catatan haid dan nifas termasuk data sensitif. Data ini hanya diolah di HP kamu, dan hanya keluar dari HP ke penyimpanan milikmu kalau kamu sendiri membuat cadangan.\n"
            "• Dasar pemrosesan: menjalankan layanan yang kamu minta (mengambil jadwal salat untuk lokasimu, mengirim pengumuman), dan persetujuanmu untuk izin lokasi dan notifikasi serta untuk daftar tunggu. Persetujuan izin bisa kamu cabut kapan saja di pengaturan HP; untuk daftar tunggu, hubungi kami.\n"
            "• Hak-hakmu: meminta akses, pembetulan, penghapusan, pembatasan, dan pemindahan data, serta menolak pemrosesan. Karena datamu ada di HP dan penyimpananmu sendiri, sebagian besar hak ini bisa langsung kamu jalankan: ubah atau hapus catatan di aplikasi, simpan cadangan ke berkas, atau ikuti cara di bagian Menghapus data. Untuk hal lain, hubungi kami di " + CONTACT + ".\n"
            "• Pengaduan: kamu juga berhak mengadu ke otoritas perlindungan data di negaramu.\n"
            "• Penyedia pihak ketiga (Google untuk Firebase dan Google Drive, Apple untuk iCloud, Aladhan, MyQuran, dan GitHub untuk situs ini) bisa memproses data di luar negaramu, termasuk di Amerika Serikat, sesuai kebijakan privasi masing-masing."
        ),
    },
    {
        "title": "Menghapus data",
        "body": (
            "Karena datamu ada di tempatmu sendiri, kamu yang memegang kendali:\n"
            "• Di HP: copot (uninstall) aplikasi untuk menghapus semua data di HP. Kalau cadangan bawaan HP aktif, data bisa kembali saat aplikasi dipasang lagi.\n"
            "• Di dalam aplikasi: bila kunci aplikasi aktif, layar kunci menyediakan Lupa PIN → Hapus semua data.\n"
            "• Cadangan Google Drive: buka Google Drive di web → Setelan → Kelola aplikasi → MuslimaDaily → Opsi → Hapus data aplikasi tersembunyi. Izin akses bisa dicabut di myaccount.google.com/permissions.\n"
            "• Cadangan iCloud: Pengaturan → [nama kamu] → iCloud → Kelola Penyimpanan Akun → MuslimaDaily → hapus data (nama menu bisa sedikit berbeda tergantung versi iOS).\n"
            "• Berkas cadangan yang kamu simpan sendiri: hapus berkasnya dari tempat kamu menyimpannya.\n\n"
            "Kami tidak menyimpan catatanmu, jadi tidak ada catatan ibadah atau haid di pihak kami."
        ),
    },
    {
        "title": "Perubahan kebijakan",
        "body": (
            "Kalau kebijakan ini berubah, versi terbarunya kami pasang di halaman ini dengan tanggal berlaku yang baru. Kalau perubahannya penting, misalnya ada koneksi baru yang mengirim data, kami akan memberitahukannya lewat aplikasi."
        ),
    },
    {
        "title": "Kontak",
        "body": (
            "Ada pertanyaan atau masukan soal privasi? Hubungi Hensatekno di " + CONTACT + "."
        ),
    },
]

# ---------------------------------------------------------------------------
# Privacy policy — English
# ---------------------------------------------------------------------------
PRIVACY_EN = [
    {
        "title": "Summary",
        "body": (
            "MuslimaDaily is a free, ad-free app that helps Muslim women keep track of missed (qada) prayers and fasts, their menstrual and postpartum (nifas) cycle, prayer times, and the Hijri calendar.\n\n"
            "In short:\n"
            "• There is no account. You don't sign up, and we have no server that stores your records.\n"
            "• Your menstrual, qada, and worship records are stored on your own phone.\n"
            "• Those records only leave your phone if you make a backup yourself to storage you own (Google Drive, iCloud, or a file you choose), or through your phone's built-in backup (Android Auto Backup/iCloud) if that feature is on.\n"
            "• No ads, no analytics, no tracking, no selling of data.\n\n"
            "Some features do need the internet, such as prayer times and announcements. Every one of those connections is explained below, including what is sent."
        ),
    },
    {
        "title": "Who we are",
        "body": (
            "MuslimaDaily is developed by PT Hensa Teknologi Berkah (Hensatekno). This policy applies to the MuslimaDaily app on Android and iOS, and to the website muslimadaily.web.id. This site is hosted on GitHub Pages, which logs visitors' IP addresses for technical purposes. The site uses no cookies, analytics, or trackers.\n\n"
            "Contact: " + CONTACT + "\n\n"
            "Effective date: " + EFFECTIVE_EN
        ),
    },
    {
        "title": "Website waiting list",
        "body": (
            "On this website you can sign up to be told when MuslimaDaily is available on Google Play or the App Store. This is separate from the app and optional.\n\n"
            "• What is stored: your email address, your choice of Android or iPhone, the page language, and the time you signed up.\n"
            "• Where: Google Cloud Firestore (part of Google's Firebase), in our Firebase project. Only we can read it.\n"
            "• What for: only to tell you the app is available. Not for ads, not sold, and not shared with anyone else.\n"
            "• How long: we delete it after that message is sent, and at the latest 12 months after you sign up.\n"
            "• Want it deleted sooner? Email " + CONTACT + " from the address you signed up with.\n\n"
            "Your waiting-list email is not linked to the app or to any records in it."
        ),
    },
    {
        "title": "Data stored on your phone",
        "body": (
            "What you record in the app is kept in a database on your phone:\n"
            "• menstrual and nifas records (including times);\n"
            "• prayer confirmations, qada debts you enter or that come from the estimation assistant, qada payment records, and fidyah records;\n"
            "• settings, such as language, your city or last location for prayer times, and reminders;\n"
            "• downloaded prayer times and the announcements inbox.\n\n"
            "We (Hensatekno) do not receive, store, or see this data. There are no user accounts, and no server of ours stores user records."
        ),
    },
    {
        "title": "Internet connections the app uses",
        "body": (
            "This is the complete list of outgoing connections, what each is for, and what is sent:\n"
            "• MyQuran prayer times (api.myquran.com): downloads the city list and monthly prayer times (Indonesian Ministry of Religious Affairs schedule). Only a city ID is sent, never coordinates.\n"
            "• Aladhan prayer times (api.aladhan.com): used outside Indonesia when your city doesn't match the MyQuran list, or when MyQuran fails. Sent: coordinates rounded to two decimal places (about 1 km), month, year, and calculation method.\n"
            "• City name from location: if you allow location, the app reads your approximate (low-accuracy) location and uses the phone's built-in geocoding service (Google's on Android, Apple's on iOS) to turn coordinates into a city name. That built-in service may send the coordinates to Google or Apple. If you don't allow location, you can pick your city manually.\n"
            "• Official dates file (esarijal.github.io/muslimadailyrepo, on GitHub Pages): public JSON files, downloaded with a plain request that carries none of your data. They contain the official start dates of Ramadan, Shawwal, and Dhul-Hijjah.\n"
            "• Announcements via Firebase Cloud Messaging (Google): each time the app starts, your phone gets an FCM token and the app subscribes to topics by language and platform (pengumuman or pengumuman-en, plus android or ios). This happens even if notification permission is not granted. Google processes this token to deliver announcements. Announcements you receive are stored in the inbox on your phone.\n"
            "• Google Drive (www.googleapis.com): only if you choose to back up to Google Drive. See Backups.\n\n"
            "As with any internet connection, the servers contacted receive your IP address and basic technical information from your phone. Your qada, menstrual, and worship data is never sent over any of the connections above, except the backup file you send to Google Drive yourself. The app uses no ads, analytics, crash reporting, or third-party trackers."
        ),
    },
    {
        "title": "Backups",
        "body": (
            "Backups are optional and only made when you tap “Back up now”. A backup contains: menstrual and nifas records, prayer confirmations, qada debts, payments, fidyah, and settings (including your saved city or location). App lock data is not included.\n\n"
            "Backup destinations you can choose:\n"
            "• Google Drive: the file is stored in the hidden app data folder of your own Google account. The app only requests the drive.appdata permission, so it cannot see any other files in your Drive, and it does not read your name or email.\n"
            "• iCloud (iPhone only): the file is stored in the app's own iCloud space in your Apple account.\n"
            "• File: you save or share the backup file to a place you choose yourself.\n\n"
            "To keep things simple, backups are not locked with an extra password. The file is compressed JSON (.json.gz). This means its safety depends on your Google or Apple account, and Google or Apple, as the storage provider, could technically read its contents. A file you save yourself can be read by anyone who has that file.\n\n"
            "Restoring a backup replaces the data on your phone with the contents of the backup.\n\n"
            "Separately from this backup feature, your phone's built-in backup (Android Auto Backup or iCloud device backup) may also store the app's data, depending on your phone settings. The app lock PIN is not included."
        ),
    },
    {
        "title": "Data from Google APIs",
        "body": (
            "MuslimaDaily uses Google APIs only for Google Drive backups, with the drive.appdata permission. This permission is used solely to save, read, and replace MuslimaDaily's backup files in the app data folder of your Drive. We do not receive those files on any server, do not use them for advertising, do not sell them, do not pass them to anyone else, and no person reads your backups.\n\n"
            + GOOGLE_STATEMENT_EN + "\n\n"
            "Full policy: " + GOOGLE_POLICY_URL
        ),
    },
    {
        "title": "App lock",
        "body": (
            "The app lock (PIN or biometrics) is optional. Your PIN is never stored as is: only its hash is stored, in the phone's secure storage (Keychain on iOS, Keystore on Android). Fingerprint or face checks are done by the phone's system; the app only receives a success or failure answer.\n\n"
            "Lock data is never sent anywhere and is not included in backups. The lock protects the app's screens; it does not encrypt the data on your phone."
        ),
    },
    {
        "title": "Phone permissions",
        "body": (
            "• Location (optional): to use prayer times for where you are. Without it, pick your city manually.\n"
            "• Notifications (optional): for prayer and other reminders scheduled on your phone, and for announcements.\n"
            "• Face ID or fingerprint (optional): only to unlock the app."
        ),
    },
    {
        "title": "Children",
        "body": (
            "MuslimaDaily is meant for Muslim women who have reached puberty and is not directed at children under 13. The app does not ask anyone for a name, email, or identity, and we do not collect personal data from app users, including children. The only personal data we receive is an email address you choose to enter on the website's waiting list."
        ),
    },
    {
        "title": "Legal basis and your rights",
        "body": (
            "This section is for you if you live in the European Union, the United Kingdom, or another country with similar data protection rules, including Indonesia's Personal Data Protection Law.\n\n"
            "• Data controller: PT Hensa Teknologi Berkah, for the connections described under Internet connections and for the website waiting list. We do not process your period, postpartum, qada, or worship records at all, because they never reach us.\n"
            "• Health data: period and postpartum records are sensitive data. They are processed only on your phone, and only leave it for storage you own when you make a backup yourself.\n"
            "• Legal basis: providing the service you ask for (fetching prayer times for your location, sending announcements), and your consent for location and notification permissions and for the waiting list. You can withdraw permission consent at any time in your phone's settings; for the waiting list, contact us.\n"
            "• Your rights: to request access, correction, deletion, restriction, and portability of your data, and to object to processing. Because your data stays on your phone and in your own storage, you can exercise most of these rights directly: edit or delete records in the app, save a backup to a file, or follow the steps under Deleting your data. For anything else, contact us at " + CONTACT + ".\n"
            "• Complaints: you also have the right to complain to the data protection authority in your country.\n"
            "• Third-party providers (Google for Firebase and Google Drive, Apple for iCloud, Aladhan, MyQuran, and GitHub for this website) may process data outside your country, including in the United States, under their own privacy policies."
        ),
    },
    {
        "title": "Deleting your data",
        "body": (
            "Because your data stays with you, you are in control:\n"
            "• On your phone: uninstall the app to delete all its data on the phone. If your phone's built-in backup is on, the data may come back when you reinstall.\n"
            "• Inside the app: when the app lock is on, the lock screen offers Forgot PIN → Delete all data.\n"
            "• Google Drive backup: open Google Drive on the web → Settings → Manage apps → MuslimaDaily → Options → Delete hidden app data. You can revoke access at myaccount.google.com/permissions.\n"
            "• iCloud backup: Settings → [your name] → iCloud → Manage Account Storage → MuslimaDaily → delete data (menu names may differ slightly depending on your iOS version).\n"
            "• Backup files you saved yourself: delete the file from wherever you stored it.\n\n"
            "We don't store your records, so there are no worship or menstrual records on our side."
        ),
    },
    {
        "title": "Changes to this policy",
        "body": (
            "If this policy changes, we will post the new version on this page with a new effective date. If the change is important, for example a new connection that sends data, we will announce it in the app."
        ),
    },
    {
        "title": "Contact",
        "body": (
            "Questions or feedback about privacy? Contact Hensatekno at " + CONTACT + "."
        ),
    },
]

# ---------------------------------------------------------------------------
# Syarat penggunaan / Terms of use
# ---------------------------------------------------------------------------
TERMS_ID = [
    {
        "title": "Tentang syarat ini",
        "body": (
            "Dengan memasang atau memakai MuslimaDaily, kamu menyetujui syarat ini. MuslimaDaily dikembangkan oleh PT Hensa Teknologi Berkah (Hensatekno).\n\n"
            "Berlaku sejak: " + TERMS_EFFECTIVE_ID
        ),
    },
    {
        "title": "Aplikasi gratis, apa adanya",
        "body": (
            "MuslimaDaily gratis dan tanpa iklan. Aplikasi disediakan apa adanya (“as is”). Kami berusaha agar perhitungan dan jadwalnya tepat, tetapi tidak menjamin aplikasi selalu bebas kesalahan, selalu tersedia, atau cocok untuk setiap keadaan. Sejauh diizinkan hukum, Hensatekno tidak bertanggung jawab atas kerugian yang timbul dari pemakaian aplikasi."
        ),
    },
    {
        "title": "Konten keagamaan",
        "body": (
            "Aturan dan penjelasan fiqh di aplikasi adalah panduan yang merujuk pada fatwa Syaikh Abdul Aziz bin Baz dan Syaikh Muhammad bin Shalih Al-Utsaimin. Panduan ini tidak menggantikan bimbingan ulama.\n\n"
            "Keadaan setiap orang bisa berbeda. Untuk kasus pribadimu, pastikan kembali kepada ustadz atau ustadzah yang kamu percaya.\n\n"
            "Jadwal salat dan tanggal hijriah adalah perkiraan dari sumber yang disebut di kebijakan privasi. Untuk awal Ramadan, Syawal, dan Dzulhijjah, ikuti penetapan resmi di negerimu."
        ),
    },
    {
        "title": "Bukan alat medis",
        "body": (
            "Pelacak haid dan nifas di MuslimaDaily dibuat untuk keperluan ibadah, bukan untuk diagnosis, pengobatan, atau kontrasepsi. Untuk masalah kesehatan, konsultasikan dengan dokter atau bidan."
        ),
    },
    {
        "title": "Data dan cadangan",
        "body": (
            "Datamu disimpan di HP kamu sendiri. Kamu bertanggung jawab membuat dan menjaga cadanganmu. Kami tidak menyimpan salinan datamu, jadi kami tidak bisa memulihkan data yang hilang, misalnya karena HP rusak, aplikasi dicopot, atau PIN terlupa tanpa cadangan.\n\n"
            "Cara aplikasi menangani data dijelaskan di Kebijakan Privasi."
        ),
    },
    {
        "title": "Pemakaian yang wajar",
        "body": (
            "Gunakan aplikasi untuk keperluan pribadi. Jangan mencoba mengganggu layanan yang dipakai aplikasi, misalnya dengan membanjiri permintaan."
        ),
    },
    {
        "title": "Perubahan syarat",
        "body": (
            "Syarat ini bisa diperbarui. Versi terbaru selalu ada di halaman ini dengan tanggal berlaku yang baru. Dengan tetap memakai aplikasi setelah perubahan, kamu menyetujui syarat yang baru."
        ),
    },
    {
        "title": "Hukum yang berlaku",
        "body": "Syarat ini tunduk pada hukum Republik Indonesia.",
    },
    {
        "title": "Kontak",
        "body": "Pertanyaan tentang syarat ini? Hubungi Hensatekno di " + CONTACT + ".",
    },
]

TERMS_EN = [
    {
        "title": "About these terms",
        "body": (
            "By installing or using MuslimaDaily, you agree to these terms. MuslimaDaily is developed by PT Hensa Teknologi Berkah (Hensatekno).\n\n"
            "Effective date: " + TERMS_EFFECTIVE_EN
        ),
    },
    {
        "title": "A free app, provided as is",
        "body": (
            "MuslimaDaily is free and ad-free. The app is provided “as is”. We try to keep its calculations and schedules accurate, but we do not guarantee that the app is always error-free, always available, or suitable for every situation. To the extent permitted by law, Hensatekno is not liable for losses arising from use of the app."
        ),
    },
    {
        "title": "Religious content",
        "body": (
            "The fiqh rules and explanations in the app are guidance that refers to the fatwas of Shaykh Abdul Aziz ibn Baz and Shaykh Muhammad ibn Salih al-Uthaymin. This guidance does not replace the counsel of scholars.\n\n"
            "Everyone's situation can differ. For your personal case, please confirm with a scholar you trust.\n\n"
            "Prayer times and Hijri dates are estimates from the sources named in the privacy policy. For the start of Ramadan, Shawwal, and Dhul-Hijjah, follow the official announcement in your country."
        ),
    },
    {
        "title": "Not a medical tool",
        "body": (
            "MuslimaDaily's menstrual and nifas tracker is made for worship purposes, not for diagnosis, treatment, or contraception. For health concerns, please consult a doctor or midwife."
        ),
    },
    {
        "title": "Your data and backups",
        "body": (
            "Your data is stored on your own phone. You are responsible for making and keeping your backups. We keep no copy of your data, so we cannot recover lost data, for example after a broken phone, an uninstall, or a forgotten PIN without a backup.\n\n"
            "How the app handles data is explained in the Privacy Policy."
        ),
    },
    {
        "title": "Fair use",
        "body": (
            "Use the app for personal purposes. Do not try to disrupt the services the app relies on, for example by flooding them with requests."
        ),
    },
    {
        "title": "Changes to these terms",
        "body": (
            "These terms may be updated. The latest version is always on this page with a new effective date. By continuing to use the app after a change, you agree to the new terms."
        ),
    },
    {
        "title": "Governing law",
        "body": "These terms are governed by the laws of the Republic of Indonesia.",
    },
    {
        "title": "Contact",
        "body": "Questions about these terms? Contact Hensatekno at " + CONTACT + ".",
    },
]

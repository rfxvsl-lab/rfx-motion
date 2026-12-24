---
name: direct-rfx-motion
description: Gunakan untuk menyutradarai, merancang, membuat, atau mengkritik animasi 3D, motion graphics bergaya After Effects, iklan produk, dan video sinematik. Gunakan Blender untuk aset 3D statis dan EffectCraft untuk seluruh timeline, kamera, compositing serta ekspor. Gunakan PhotoCraft, VectorCraft, SoundCraft, FilmCraft dan DesignCraft dari ArtCraft untuk retouch, lettering, mixing, potongan video dan materi cetak. Terapkan juga pada storyboard, parallax, tipografi manual, kamera terukur dan revisi hasil generik atau AI slop. Gunakan juga untuk proyek selain RFX, termasuk produksi berulang untuk klien yang sama: pengukuran referensi, STYLE.md per klien, template terkunci, loop QA hook-first dan cek pra-posting terukur.
---

# RFX Motion Direction

**Edisi 03 · 23 Desember 2026**  
Panduan mandiri untuk motion graphics, iklan pendek dan sinematografi 3D. Gunakan di repositori sebagai panduan produksi atau simpan sebagai `direct-rfx-motion/SKILL.md` untuk lingkungan yang mendukung format skill. Edisi ini menambah lapisan sistem produksi berulang di atas penyutradaraan yang sama: pengukuran referensi, gaya klien yang dikunci tertulis, template dari edit master, loop QA dan cek pra-posting terukur.

[Alur produksi](#alur-produksi-rfx) · [Alat ArtCraft](references/artcraft.md) · [Sistem produksi berulang](#sistem-produksi-berulang) · [Contoh MIC 2 V2](#contoh-teruji-dari-mic-2-v2) · [Studi visual](#sembilan-studi-visual) · [Kamera](#kamera-dan-fokus) · [Kalkulator](#lampiran-kalkulator-python-3)

> Contoh pemakaian — Gunakan `$direct-rfx-motion` untuk membuat preview vertikal tiga detik. Telunjuk menaikkan fader dan fokus berpindah ke skala nol. Pertahankan audio yang disetujui dan pastikan timing masih bisa diedit setelah proyek dibuka kembali.

Mulai dari keputusan yang terlihat di layar. Deskripsikan apa yang diinginkan tokoh, apa yang berubah, dan satu benda yang membuat perubahan itu bisa terlihat. Tolak hasil generik saat menilai karya sendiri. Perbaiki bagian yang gagal sebelum menyerahkan hasil.

## Alur produksi RFX

**Buat aset 3D di Blender. Kerjakan seluruh timeline dan ekspor final di EffectCraft.** Terapkan alur ini sejak preview pertama sampai master, kecuali pengguna meminta alur lain.

| Tahap | Pekerjaan | Hasil |
|---|---|---|
| Blender | Modelkan bagian yang terlihat, atur skala, titik putar, pose dasar, UV, material dan tekstur. Simpan detail permukaan ke tekstur bila perlu. | Sumber `.blend` statis dan aset `.glb` terpisah untuk bagian yang bergerak sendiri |
| PhotoCraft, VectorCraft | Bila dibutuhkan, retouch dan masking gambar, lettering, logo dan ikon. | PNG transparan dan SVG, beserta sumber berlayer |
| SoundCraft | Bila dibutuhkan, mixing VO, musik, ambience dan foley. | WAV per stem atau satu mix, beserta sesi `.scraft` |
| EffectCraft | Impor model ke komposisi Advanced 3D. Atur blocking, kamera, fokus, cahaya dinamis, bayangan, animasi, kurva, tipografi, transisi, efek dan audio di timeline. | Proyek `.ecproj` dengan layer dan keyframe yang bisa disunting |
| Pemeriksaan | Buka ulang proyek dari folder lain, ubah satu keyframe pada salinan, periksa dampaknya, lalu ekspor dari proyek asli di EffectCraft. | Preview atau master sesuai brief, beserta sumber portabel bila diminta |

Jangan merender seluruh shot di Blender lalu menjadikan urutan PNG atau video sebagai dasar animasi di EffectCraft. Saat timing, framing, fokus atau suara berubah, revisi langsung di `.ecproj`. Kembali ke Blender hanya saat asetnya perlu berubah. Gunakan Remotion jika diminta secara khusus.

FilmCraft hanya untuk memotong atau menggabungkan master yang sudah selesai. DesignCraft untuk poster dan materi cetak dari aset yang sama. Baca [Alat ArtCraft](references/artcraft.md) sebelum memakai salah satunya. Tiga aturan serah terima yang paling sering menentukan hasil:

- Dari PhotoCraft serahkan PNG, bukan PSD atau `.pcraft`. Impor langsung bisa memberi pinggiran putih, menghilangkan grading, atau menurunkan resolusi tanpa pesan galat.
- Tulis waktu SoundCraft sebagai teks seperti `"0:32.600"`. Angka polos dibaca sebagai sampel.
- Status sukses dari CLI atau MCP bukan bukti hasil. Buka gambar atau ukur suaranya setelah setiap serah terima.

Sebelum membuat shot lengkap, baca [Alur kerja Blender dan EffectCraft](#alur-kerja-blender-dan-effectcraft) dan uji bagian tersulit selama 2–3 detik. Jika ada kendala impor atau ekspor, jelaskan batas yang teruji. Pertahankan timeline di EffectCraft dan kerjakan bagian yang masih bisa diselesaikan.

## Tentukan hasil yang diminta

- **Rencana** — tulis logline, satu ide visual, pembagian waktu, aksi, kalimat yang betul-betul tampil, suara, dan shot paling berisiko untuk diuji. Tandai asumsi. Jangan mengaku sudah merender.
- **Produksi** — pertahankan materi yang telah disetujui. Buat animatic, uji shot sulit, lalu render dan periksa file final. Simpan sumber yang bisa disunting sesuai permintaan.
- **Revisi** — pisahkan yang terkunci dan yang diubah. Beri timecode, gejala yang terlihat, penyebab yang diduga, perbaikan, dan cara memeriksanya. Pertahankan kamera atau audio yang sudah disukai kecuali perubahan memang memerlukannya.
- **Studi referensi** — periksa rekaman yang tersedia. Bedakan pengamatan dari dugaan. Untuk tindakan cepat periksa beberapa frame berurutan. Jangan menyimpulkan focal length, software, atau rig persis dari tampilan akhir.

## Rancang satu adegan sampai bekerja

1. Catat rasio, durasi, fps, platform, bahasa, sumber harga atau klaim, dan hak aset. Gunakan ukuran proyek yang ada. Bila kosong, mulai uji vertikal pada 1080 × 1920, 30 fps. Untuk versi horizontal, blok ulang posisi mata, ruang gerak, teks dan jalur kamera.
2. Tulis aksi dengan kata kerja spesifik. Contoh, “Ibu jari menahan pengunci, telunjuk memutar cincin hingga dua garis bertemu.” Uji dengan mematikan logo. Bila merek apa pun bisa menggantikannya tanpa mengubah aksi, tunjukkan satu perilaku produk yang khas.
3. Buka [Studi gerak dan pilihan alat](#studi-gerak-dan-pilihan-alat). Pilih satu prinsip gerak dan satu prinsip grafis. Rancang properti, motif dan urutan baru. Jaga perbedaan antara edisi dengan mengganti konflik, lokasi, cara kerja benda dan penyelesaian.
4. Buat blocking dalam meter. Tentukan benda depan, subjek, latar, posisi kamera awal dan akhir. Ukur menurut [Kamera dan fokus](#kamera-dan-fokus). Untuk close-up, hitung bidang pandang dan toleransi fokus dengan `scripts/lens.py`. Catat ulang saat kamera, target atau focal length berubah.
5. Beri benda utama volume sungguhan di Blender. Modelkan sisi belakang yang terungkap, sambungan, tebal bahan, bevel sesuai skala dan detail pakai di titik sentuh. Uji tampak miring dalam material abu-abu. Kunci harus punya batang yang bisa masuk, lubang dan poros gagang harus segaris. Pakai bidang datar hanya bila sesuai sifat benda atau bahasa kolase yang dipilih.
6. Bangun pencahayaan dari sumber di lokasi. Periksa arah bayangan kontak, pantulan dan siluet di tengah gerak. Animasikan gerak sebab-akibat, misalnya ujung kabel berhenti lebih dulu, lengkungannya menyusul. Periksa telapak, pergelangan dan jari ketika menggenggam. Beri tiap jari waktu tekan, tahan dan lepas yang sesuai bebannya. Untuk close-up, variasikan warna kulit, kekasaran permukaan dan lipatan ruas pada skala nyata. Uji detailnya di ukuran tayang.
7. Desain huruf secara manual. Pisahkan salinan teks, artwork, badan objek, kaca, dan pantulan. Tentukan peran tiap gaya huruf, grid, baseline, kerning, kontras dan ruang kosong. Rancang satu ciri khas, misalnya ekor R sejajar garis indikator. Cocokkan cetakan melalui UV, layar lewat satu permukaan emisi, dan overlay lewat layer terpisah. Hindari dua versi teks yang saling menimpa. Matikan efek dan baca lagi pada ukuran ponsel.
8. Tentukan frame awal, antisipasi, aksi, kontak, dan diam. Atur kurva kecepatan serta lintasan secara terpisah. Percepat ketika pandangan tertutup atau arah berganti. Beri waktu baca setelah gerak. Hindari Easy Ease, overshoot atau guncangan seragam. Gunakan time remap hanya untuk tujuan tertentu dan cek kontinuitas di sekitar kontak.
9. Susun VO, ambience, musik dan foley pada trek terpisah. Untuk RFX, pertahankan take Vanya yang sudah disetujui bila tersedia dan diminta. Pertahankan musik dan SFX yang dikunci. Tempatkan klik fisik tepat saat kontak, whoosh pelan untuk perlintasan yang cukup cepat. Sisakan hening. Hindari bunyi “tuing” dan swish setiap cut. Bila ada sensor, periksa VO, layar, pantulan dan subtitle.
10. Uji animatic tanpa audio, lalu dengarkan tanpa gambar. Periksa frame pertama, puncak gerak, kontak ±2 frame, fokus mendarat, dan akhir. Tinjau ekspor pada kecepatan normal, 0,25× dan ukuran ponsel dengan overlay platform terkini. Verifikasi durasi, fps, orientasi, audio, sinkronisasi, clipping dan ejaan.

## Catatan per shot

| Frame masuk–keluar | Aksi dan titik baca | Gate, mm, f-stop | Kamera → subjek / fokus / latar | Gerak, kontak dan suara | Bukti lolos |
|---|---|---|---|---|---|
| 000–059, 30 fps | Dua takik bertemu | 20,25 × 36 mm, 60 mm, f/5.6 | 0,42 / 0,42 / 1,20 m, sepanjang sumbu | Antisipasi f08, klik f32, diam f40–59 | Kedua takik tajam, jari berhenti di permukaan |

## Tolak atau perbaiki sebelum rilis

| Gejala | Uji cepat | Tindakan |
|---|---|---|
| Gerak terkunci di hasil render | Geser satu keyframe fader atau kamera di salinan proyek | Pisahkan model dan pulihkan kontrol geraknya di EffectCraft |
| Tangan terlihat seperti plastik | Periksa pantulan, pori dan lipatan di bawah dua arah cahaya | Variasikan respons permukaan dan warna lokal. Kurangi bintik yang terbaca sebagai kotoran |
| Kamera hanya memperbesar poster | Geser kamera menyamping dan lihat tepi objek | Modelkan bidang yang muncul, atur jarak dan oklusi |
| Teks tampak ditempel | Matikan layer cetak, periksa apakah tulisan masih ada | Bersihkan basis, susun ulang huruf, samakan perspektif dan cahaya |
| Gerak terasa otomatis | Baca grafik kecepatan dan tonton tanpa musik | Pindahkan aksen ke aksi, sisakan jeda, hapus gerak tanpa fungsi |
| Sorot dan blur menutupi informasi | Matikan bloom, grain dan DOF | Perbaiki hierarki dan cahaya, ukur fokus, hidupkan efek seperlunya |
| Informasi terlihat palsu | Cocokkan dengan sumber dan alur yang berlaku | Ganti data, tandai simulasi atau hapus klaim |
| Suara terasa berlebihan | Dengarkan di speaker ponsel | Kurangi efek yang menutup konsonan dan hentikan bunyi dekoratif |

Catat hasil sebagai **teruji**, **perkiraan**, atau **belum dicek**. Saat sumber tidak ada atau render gagal, sebutkan batasnya dan serahkan bagian yang benar-benar selesai. Jangan mengemas footage, identitas, font, model, rekaman suara atau musik pihak lain tanpa izin redistribusi.

## Sistem produksi berulang

Penyutradaraan menentukan satu video bagus. Sistem ini membuat video berikutnya untuk klien yang sama tetap bagus tanpa mengulang keputusan dari nol. Terapkan sejak proyek kedua untuk klien yang sama, atau sejak awal bila brief-nya memang seri.

### Ukur referensi sebelum meniru gayanya

Jangan menerapkan gaya referensi dari ingatan. Buat dokumen pengukuran lebih dulu, satu file per referensi, berisi angka dan catatan yang bisa diperiksa ulang:

| Yang diukur | Cara mencatat |
|---|---|
| Ritme potong | Durasi tiap shot dalam detik, titik cut terhadap beat atau kata, shot terpanjang dan terpendek |
| Framing | Skala shot dominan, posisi subjek di frame, ruang kosong di atas kepala dan di sisi teks |
| Kamera | Diam, geser, atau dorong; kecepatan gerak relatif terhadap durasi shot |
| Caption | Posisi, ukuran relatif terhadap lebar frame, jumlah kata per baris, cara kata aktif ditandai |
| Warna dan cahaya | Arah cahaya, kontras, saturasi, warna aksen dan di mana aksen itu muncul |
| Suara | Level musik terhadap suara, titik efek bunyi, jeda hening |

Bedakan pengamatan dari dugaan, sama seperti studi referensi di atas. Sesudah terukur, terapkan angkanya ke footage sendiri lalu sesuaikan dengan aksi dan benda khas proyek ini. Mengukur bukan menyalin: konflik, lokasi dan penyelesaian tetap dirancang baru.

### Kunci gaya klien di STYLE.md

Untuk klien berulang, simpan satu `STYLE.md` di folder klien berisi gaya yang sudah disetujui: rasio dan durasi baku, font dan perlakuan caption, palet dan aksen, ritme potong, perlakuan logo, musik dan level suara, hal yang ditolak klien, serta contoh edit yang disetujui sebagai acuan. Edit berikutnya wajib mengikuti dokumen itu. Bila gaya berubah, perbarui `STYLE.md` lebih dulu, baru edit; jangan biarkan dokumen dan hasil berbeda. Keputusan lisan yang tidak tertulis dianggap belum dikunci.

### Satu edit master jadi template terkunci

Edit pertama yang disetujui klien dijadikan template: struktur timeline, posisi caption dan logo, kurva gerak baku, preset warna dan audio dikunci sebagai titik awal seri berikutnya. Variasi berikutnya dibuat dari template itu dengan mengganti footage, teks dan aksi, bukan menyusun ulang dari kosong. Bagian template yang berubah untuk satu video dicatat sebagai pengecualian, bukan diam-diam menjadi gaya baru. Template yang sudah tidak cocok dengan `STYLE.md` diperbarui sekali, lalu dipakai lagi.

### Loop QA per potongan, hook-first

Periksa hasil per potongan sebelum render final, mulai dari yang paling menentukan:

1. **Lima detik pertama.** Tonton tanpa konteks. Dalam lima detik penonton harus tahu ini tentang apa dan kenapa lanjut menonton. Bila hook-nya baru muncul sesudah itu, pindahkan atau potong pembukanya.
2. **Safe zone.** Periksa frame dengan overlay platform tujuan. Wajah, produk, caption dan logo tidak boleh tertutup tombol, nama akun, atau bilah bawah.
3. **Subtitle kata per kata.** Putar dengan suara. Kata aktif harus berganti tepat saat kata itu diucapkan, bukan mendahului atau tertinggal. Periksa ejaan nama, angka dan istilah.
4. **Sisa potongan.** Lanjutkan per shot: kontak dan fokus seperti pemeriksaan adegan di atas, tidak ada frame hitam atau beku tak sengaja, transisi tidak memotong kata.
5. Perbaiki yang gagal, lalu ulangi dari potongan yang berubah. QA selesai bila satu putaran penuh tanpa temuan baru.

### Agent wajib membuka render sendiri

Hasil render tidak dinilai dari log, status ekspor, atau klaim alat. Buka file finalnya: ambil frame di awal, hook, kontak, puncak gerak dan akhir, lihat pada ukuran tayang sebenarnya, dan dengarkan audionya. Nilai yang terlihat di frame itu, sebutkan yang teruji dan yang belum dicek. Render yang belum dibuka sendiri belum boleh disebut selesai.

### Cek pra-posting terukur

Sebelum deliver atau posting, isi checklist angka ini. Kosong berarti belum dicek, bukan lolos.

| Cek | Angka yang dicatat |
|---|---|
| Durasi dan rasio | Detik final, resolusi, fps, orientasi |
| Hook | Detik keberapa janji video terbaca |
| Safe zone | Caption, wajah dan logo di luar area tertutup platform, ya/tidak per elemen |
| Caption | Kata per kata sinkron ucapan, ejaan bersih, terbaca di ukuran ponsel |
| Audio | Loudness terukur, puncak tidak clipping, suara jelas di speaker ponsel |
| Warna | Tidak ada clipping highlight/shadow yang menghilangkan detail penting |
| File | Nama file, format, ukuran, sumber proyek portabel bila diminta |

Simpan checklist terisi bersama proyek. Seri berikutnya membandingkan angka ini, bukan mengandalkan ingatan bahwa kemarin "sudah aman".

---

## Studi gerak dan pilihan alat

### Sembilan studi visual

Waktu di bawah menunjukkan sampel frame, bukan daftar titik cut. Nama pendek merujuk ke awalan nama klip. Gunakan observasi untuk membuat keputusan baru. Tidak ada media sumber dalam paket ini.

| Klip dan detik | Yang tampak | Latihan yang bisa dipakai ulang |
|---|---|---|
| 2d3e8f37 · 5,1 / 10,1 / 15,2 | Tiang, kabel dan rambu berlapis. Huruf oranye berada di sekitar tiang. Ruang terbuka ke halte dan horizon laut. | Biarkan benda dekat menutup satu kata. Geser kamera hingga kata terungkap, lalu hentikan pada ruang kosong yang luas. |
| 637dfcdd · 2,4 / 4,8 / 7,1 | Siluet lubang kunci di tengah daun, bidang putih lalu lanskap pastel berjudul hijau. Tampilan kerja memperlihatkan bidang bertingkat dan kurva. | Lintasi celah dengan ukuran yang masuk akal. Tempatkan sorot di balik celah sehingga transisi terang punya sumber. |
| 6570d604 · 3,7 / 7,5 / 14,9 | Pita biru miring, lembar melengkung, huruf tinggi dan mobil biru di garis dasar. | Ubah satu garis huruf menjadi lintasan benda. Uji apakah arah baca tetap jelas ketika lembar melengkung. |
| 6b2a3e2d · 7,1–17,7 / 21,2 | Atlet hitam putih, jejak kuning dan peta. Hasil jadi, ruang kerja dan timeline terlihat bersama. | Pisahkan kelompok subjek pada kedalaman berbeda. Periksa dari samping kapan subjek depan menutup potongan berikutnya. |
| bb40bd22 · 2,5 / 7,4 / 14,8 | Piala dan huruf ramping berganti heliks merah putih lalu pola segi enam. | Pertahankan satu bentuk atau ritme garis melalui perubahan medium. Uji kecocokan kontur pada dua frame di sekitar cut. |
| bb6b54ec · 3,8 / 5,7 / 9,6 | Huruf tinggi bertingkat, aksen merah menyilang wajah, lalu sepasang mata di bidang hitam. | Susun kontras lebar huruf dan satu aksen miring. Kosongkan layar tepat sebelum ekspresi penting. |
| befbde3b · 4,0 / 8,1 / 12,1 / 20,2 | Jantung kecil, kartu ratu dan as sekop, kemudian susunan kartu di bidang terang. | Buat satu simbol berpindah skala dari benda ke cetakan. Jaga konsistensi sudut, margin dan tebal tepi. |
| ce9e597c · 1,7 / 5,1 / 6,8 | Pusaran hijau putih menuju celah terang dan judul. Tampilan kerja memperlihatkan susunan kedua sisi. | Bangun lorong asimetris. Sisakan jalur pandang untuk judul saat elemen terdekat keluar frame. |
| e69d0c0b · 4,3 / 8,7 / 13,0 / 21,7 / 26,1 | Jam pasir, mata dekat, papan di antara tokoh, meja kerja lalu benda di bawah sorot cahaya. | Buat mata mengantar ke objek yang dilihat. Desain teks di dalam lokasi dan jaga kesinambungan arah cahaya. |

**Uji parallax.** Tempatkan tiga penanda pada 0,3 m, 1 m dan 4 m. Geser kamera 2 cm ke kanan tanpa rotasi. Pada 20 mm dengan lebar gate 20,25 mm dan 1080 px, penanda diam bergeser ke kiri sekitar 71, 21 dan 5 px. Gunakan rumus pergeseran = translasi × focal length × lebar piksel / (kedalaman × lebar gate). Samakan unit translasi dan kedalaman. Ulangi dengan properti final. Bila semua tepi bergeser sama, cek parenting, posisi dan hasil flatten.

### Alur kerja Blender dan EffectCraft

#### Siapkan aset di Blender

1. Gunakan [Blender](https://www.blender.org/) untuk membuat model pada ukuran nyata. Pisahkan bagian yang perlu dianimasikan secara mandiri. Untuk mixer, pisahkan panel, perangkat keras, fader aktif, indikator dan jari. Gabungkan komponen diam bila tidak mengganggu oklusi.
2. Tempatkan titik putar pada poros mekanis atau sendi. Catat satuan, orientasi sumbu, posisi awal dan nama model. Pertahankan acuan ini saat mengekspor ulang.
3. Pertahankan bentuk tiga dimensi, ketebalan, sisi belakang, normal dan UV. Uji tekstur pada sudut kamera paling ekstrem. Hindari menanam bayangan benda bergerak atau pantulan yang harus berubah ke dalam tekstur statis. Jika sebagian cahaya disimpan ke tekstur, periksa apakah pencahayaan berlipat atau terlihat menempel saat sudut berubah.
4. Simpan sumber statis yang bisa diedit. Ekspor GLB tanpa animasi shot. Uji model yang paling sulit sebelum mengekspor semuanya. Ukur kebutuhan memori dan waktu preview. Kurangi detail yang tidak terlihat dan pakai ulang aset identik bila perlu.

#### Susun adegan di EffectCraft

1. Buat komposisi [EffectCraft](https://github.com/storytold/effectcraft) dengan rasio, resolusi, fps dan durasi sesuai brief. Pilih Advanced 3D untuk model GLB. Catat versi yang benar-benar dipakai.
2. Impor GLB sebagai layer model. Cocokkan skala dengan benda yang ukurannya diketahui. Periksa arah gerak, pivot, UV, transparansi dan urutan kedalaman. Pasang kamera utama di sini. Lakukan uji parallax dengan translasi menyamping.
3. Tandai antisipasi, kontak, tekanan, aksi utama, pelepasan dan jeda baca. Buat keyframe pada layer terkait. Susun kurva kecepatan dan lintasan dengan Graph Editor. Pilih jumlah keyframe secukupnya agar timing mudah direvisi.
4. Atur perpindahan fokus, pantulan, bayangan kontak dan animasi lampu mengikuti aksi. Periksa detail pada frame sebelum, tepat saat, dan setelah kontak. Bila ujung jari berbayang ganda, bandingkan hasil dengan shutter lebih pendek, jumlah sampel berbeda atau motion blur dimatikan pada layer bermasalah.
5. Pisahkan teks yang perlu direvisi dari model, kaca dan efek akhir. Simpan VO, musik, ambience dan foley di trek sendiri. Cocokkan bunyi kontak dengan marker visual. Kunci materi yang telah disetujui.
6. Gunakan preview setengah atau seperempat resolusi untuk menyusun timing. Periksa fokus, tepi, tekstur dan huruf pada resolusi penuh. Ekspor master langsung dari EffectCraft pada ukuran yang disepakati.

#### Contoh teruji dari MIC 2 V2

Blender 4.3.2 menyimpan aset statis. EffectCraft 0.27.0 menjalankan komposisi 1080 × 1920, 30 fps, 3 detik. Contoh ini memakai 90 frame bernomor 0–89. Gunakan angkanya hanya untuk mempelajari ritme shot ini.

| Frame | Peristiwa | Yang diperiksa |
|---|---|---|
| 17–23 | Telunjuk menyentuh dan menekan cap | Bunyi sentuhan tepat waktu. Fader masih diam |
| 25–59 | Fader bergerak 55 mm hingga 0 dB | Ujung jari tetap menempel. Bayangan mengikuti cap |
| 62–73 | Jari terangkat dan fokus berpindah ke garis nol | Jari lain mengikuti dengan jeda. Angka terbaca |
| 74–89 | Penanda tetap pada nol | Tidak ada lompatan atau pantulan yang menutup angka |

Pada contoh ini, setiap jari memiliki transformasi terpisah dan telunjuk berubah skala sedikit saat menekan. Pose ruasnya tetap. Jika shot membutuhkan sendi yang menekuk sendiri, siapkan segmen berpivot di Blender, lalu uji hubungan induk–anak dan kontrol rotasi di EffectCraft. Periksa sambungan agar tidak terbuka ketika jari menekuk.

#### Serahkan proyek yang dapat disunting

Sertakan `.ecproj`, sumber `.blend`, model, tekstur eksternal bila ada, audio dan lisensi yang diperlukan. Gunakan jalur relatif. Ekstrak paket ke folder baru dan pastikan media dimuat tanpa bergantung pada folder kerja lama. Pada salinan, geser satu keyframe dan pastikan timing bisa diubah tanpa membuka Blender. Bandingkan satu frame hasil ekspor dengan komposisi. Verifikasi durasi, jumlah frame, resolusi dan sinkronisasi audio.

### Karakter dan interaksi

Gunakan hanya modul yang dibutuhkan shot. Periksa halaman proyek, versi, lisensi kode, bobot model, basis tubuh, contoh dan hak orang yang terlihat secara terpisah. Simpan bukti sumber dan izin. Daftar ini merujuk dokumentasi, tanpa bundel model atau jaminan kompatibilitas.

| Sumber | Gunakan saat | Serah terima dan tes |
|---|---|---|
| [Humanoit](https://github.com/azakhary/humanoit) | Perlu membentuk wajah dan menyesuaikan pakaian di browser | Simpan proyek yang dapat diedit sebelum ekspor GLB atau OBJ. Uji siluet tiga perempat, lipatan bahu dan penetrasi kain saat pose berubah. Cek LICENSES.md untuk komponen lain. |
| [charbaby](https://github.com/directed-games/charbaby) | Perlu prototipe karakter ber-rig dari foto berizin | Eksperimental. Periksa kebutuhan komputasi dan platform sebelum memilih jalur lokal. Cek putaran model, bobot deformasi, bahu, rahang dan siku sebelum animasi. Jangan asumsikan struktur rig cocok. |
| [Mesh2Hair](https://github.com/vibegameengine/mesh-2-hair) | Rambut sculpt tampak seperti helm pada close-up | Periksa format GLB masukan, pemisahan kulit dan dukungan WebGPU. Uji groom Alembic .abc pada kulit kepala. Periksa skala, akar menempel, arah helai, tabrakan dan gerak susulan. |
| [Handcraft](https://github.com/kevintngo/handcraft) | Butuh acuan genggaman, tekan, lepas dan interaksi jari | Pilih gerak dari 64 animasi. Periksa versi Blender atau gunakan GLB dengan tangan referensi. Pelajari gerak pergelangan dan jari lalu atur ulang timing kontak di EffectCraft sesuai ukuran prop. Dari 60 ke 30 fps, ubah berdasarkan waktu. Event 0,6 detik tetap 0,6 detik. |

Untuk tangan yang menyentuh benda, tandai awal sentuh, kompresi, perpindahan beban dan lepas. Kunci titik genggam saat prop ikut tangan. Periksa dari kamera final dan samping. Saat jari melepas, beri bobot pada benda dan selisih waktu antarjari. Jika shot hanya butuh jari, prioritaskan rig tangan dan permukaan yang disentuh.

---

## Kamera dan fokus

### Muat ukuran sebenarnya

- Pakai 1 unit Blender = 1 m. Ukur lebar properti. Untuk benda 10 cm yang mengisi 70% lebar gambar, target lebar bidang pada subjek sekitar 14,3 cm.
- Pilih gate aktif, yaitu bidang sensor yang benar-benar masuk hasil. Preset vertikal memakai 20,25 × 36 mm, piksel persegi, 1080 × 1920. Bila memakai kamera uji aset di Blender, pilih Perspective, Sensor Fit **Vertical**, tinggi 36 mm, skala render 100%. Untuk 1920 × 1080 gunakan tinggi 20,25 mm agar lebar tetap 36 mm. Tetapkan ulang posisi kamera.
- Ukur dari pusat proyeksi kamera sepanjang arah pandang. Di luar pusat layar gunakan kedalaman aksial. Periksa konvensi sumbu di tiap aplikasi. Di tiap keyframe catat jarak ke detail subjek d, bidang fokus s dan latar b secara terpisah. Fokuskan ke titik kontak atau mata terdekat. Di EffectCraft, animasikan Focus Distance pada kamera dan periksa hasil ketika kamera bergerak.
- Pilih posisi untuk perspektif. Dari posisi tetap, ganti focal length untuk mengatur cakupan. Bergerak mendekat dengan lensa lebih lebar mengubah perbandingan ukuran benda depan dan belakang. Translasi kamera menimbulkan parallax. Zoom optik dari titik tetap tidak menghasilkan pergeseran relatif yang sama.
- Mulai eksplorasi pada 18–28 mm untuk melintas dekat benda, 35–50 mm untuk ruang dan aksi, atau 55–100 mm untuk detail dari jarak kerja lebih jauh. Ini rentang uji dengan gate di atas. Cek batas fokus dekat lensa fisik, clipping dan ruang gerak model.

### Kalibrasi kamera EffectCraft

Untuk piksel persegi, tentukan Zoom dalam piksel dengan rumus **focal length × tinggi gambar / tinggi gate aktif**. Gunakan satuan mm untuk lensa dan gate. Untuk lensa 65 mm, gate vertikal 36 mm dan tinggi 1920 px, Zoom ≈ 3466,67 px. Pertahankan titik pandang saat membandingkan hasil proyeksi.

Tetapkan skala dunia saat impor GLB. Dalam contoh MIC 2 V2, 1 m = 10.000 unit komposisi, jadi pergeseran 55 mm setara 550 unit. Fokus 0,27 m setara 2.700 unit pada skala itu. Jangan memasukkan angka f-stop langsung sebagai nilai Aperture dalam piksel. Bandingkan detail tajam dan ukuran blur pada frame uji sebelum mengunci setelan.

### Jalankan kalkulator

Untuk menjalankan contoh ini, simpan [kode lampiran](#lampiran-kalkulator-python-3) sebagai `scripts/lens.py`. Jalankan Python 3 dari folder induk `scripts`. Rumus dan tabel di bawah juga dapat dipakai langsung tanpa instalasi.

```sh
python3 scripts/lens.py --mm 20 --stop 1.8 --focus .35 --background 5
python3 scripts/lens.py --mm 20 --stop 1.8 --focus 2 --background 5
python3 scripts/lens.py --mm 60 --stop 5.6 --subject .43 --focus .42 --background 1.2
python3 scripts/lens.py --mm 40 --stop 4 --focus 1 --background 4 --pixels 1920 1080 --gate-height 20.25 --coc .01875
```

Jarak dalam meter. Focal length, tinggi gate, dan ambang ketajaman (CoC) dalam mm. Tanpa `--subject`, d sama dengan s. Untuk ambang 1 piksel pakai tinggi gate dibagi tinggi hasil dalam piksel. Pilih ambang sesuai ukuran tayang dan kebutuhan keterbacaan.

| Lensa | Fokus = subjek | Latar dari kamera | Lebar bidang | Rentang tajam perkiraan | Diameter blur latar |
|---|---:|---:|---:|---:|---:|
| 20 mm f/1.8 | 0,35 m | 5 m | 35,44 cm | 34,05–36,00 cm | 33,4 px |
| 20 mm f/1.8 | 2 m | 5 m | 202,50 cm | 1,714–2,401 m | 3,6 px |
| 50 mm f/1.8 | 0,875 m | 5,525 m | 35,44 cm | 86,54–88,49 cm | 75,6 px |
| 60 mm f/5.6 | 0,42 m | 1,2 m | 14,18 cm | 41,56–42,45 cm | 61,9 px |

Dua baris pertama mengubah jarak fokus dan posisi subjek. Bandingkan baris pertama dan ketiga untuk framing setara. Kamera mundur 52,5 cm, jarak subjek ke latar tetap. Rentang tajam di subjek hampir sama meski ukuran blur latarnya berubah. Karakter bokeh juga bergantung pada bentuk bukaan, highlight dan lensa. Angka mm kecil tidak menjamin bokeh kuat.

### Perhitungan dan pemeriksaan

Gunakan satuan mm dalam rumus. Ambil lebar gate W, focal length f, angka aperture N, ambang c dan tinggi gate H. Untuk proyeksi perspektif, lebar bidang = W × d / f dan sudut horizontal = 2 atan(W / 2f). Estimasi jarak kerja untuk lebar bidang target L adalah d = f × L / W.

Untuk lensa tipis ideal, tetapkan k = N c (s − f) / f². Batas dekat = s / (1 + k), jauh = s / (1 − k) atau tak hingga bila k ≥ 1. Diameter blur pada kedalaman z = f² |z − s| / [N z (s − f)]. Kalikan dengan tinggi piksel / H. Ini estimasi optik untuk merencanakan shot. Perbedaan model blur renderer, focus breathing, makro, dan bentuk iris bisa mengubah hasil. Jangan menjanjikan ukuran bokeh render persis.

1. Letakkan penggaris virtual sejajar bidang sensor di kedalaman subjek dan cek framing tanpa DOF. Uji kamera awal, tengah dan akhir.
2. Hidupkan DOF, periksa render detail penting pada 100%. Untuk benda miring ukur kedua ujungnya. Bila satu ujung kabur, naikkan angka f, ratakan sudut atau pindahkan fokus. Periksa ulang pantulan kaca.
3. Contoh perpindahan fokus pada 30 fps, tahan di tangan sampai f12, mulai pindah f13, mendarat di indikator f24 dan beri waktu baca. Ukur ulang ketika dolly bergerak. Uji hasil tanpa motion blur agar salah fokus mudah terlihat.
4. Mulai shutter 180° atau 1/60 detik pada 30 fps. Uji 90° bila teks bergerak terlalu kabur. Bandingkan dengan memperlambat gerak atau memperpanjang diam. Hindari motion blur ganda saat compositing.

Rujukan lanjutan tersedia di [kamera Blender](https://docs.blender.org/manual/en/latest/render/cameras.html), [panduan aperture Nikon](https://www.nikonusa.com/learn-and-explore/c/tips-and-techniques/how-to-use-aperture-and-nd-filters-to-control-the-depth-of-field-in-movies) dan [persamaan DoF](https://www.dofmaster.com/equations.html).

---

## Lampiran kalkulator Python 3

```python
#!/usr/bin/env python3
"""Perspective framing plus thin-lens estimates. No external packages."""
import argparse
import math

def calculate(mm, stop, focus, subject, background, height, width_px, height_px, coc):
    vals = (mm, stop, focus, subject, background, height, width_px, height_px, coc)
    if not all(math.isfinite(n) and n > 0 for n in vals):
        raise ValueError("Use finite positive values.")
    s, d, b = (1000 * v for v in (focus, subject, background))
    if min(s, d, b) <= mm:
        raise ValueError("Distances must exceed the focal length.")
    if b <= d:
        raise ValueError("Background must be behind the subject.")
    width = height * width_px / height_px
    pitch = height / height_px
    k = stop * coc * (s - mm) / mm**2
    def blur(z):
        return mm**2 * abs(z - s) / (stop * z * (s - mm)) / pitch
    return {
        'gate_width_mm': width, 'gate_height_mm': height,
        'horizontal_fov_deg': math.degrees(2 * math.atan(width / (2 * mm))),
        'vertical_fov_deg': math.degrees(2 * math.atan(height / (2 * mm))),
        'frame_width_at_subject_m': width * subject / mm,
        'frame_height_at_subject_m': height * subject / mm,
        'near_m': focus / (1 + k),
        'far_m': focus / (1 - k) if k < 1 else math.inf,
        'coc_px': coc / pitch, 'subject_blur_px': blur(d),
        'background_blur_px': blur(b)
    }

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mm', type=float, required=True, help='Focal length in mm')
    p.add_argument('--stop', type=float, required=True, help='Aperture f-number')
    p.add_argument('--focus', type=float, required=True, help='Axial focus in metres')
    p.add_argument('--subject', type=float, help='Axial metres, defaults to focus')
    p.add_argument('--background', type=float, required=True, help='Axial metres')
    p.add_argument('--gate-height', type=float, default=36, help='Active height in mm')
    p.add_argument('--pixels', type=int, nargs=2, default=(1080,1920), metavar=('W','H'))
    p.add_argument('--coc', type=float, default=0.01875, help='Acceptable blur in mm')
    a = p.parse_args()
    try:
        res = calculate(a.mm, a.stop, a.focus, a.focus if a.subject is None else a.subject,
                        a.background, a.gate_height, *a.pixels, a.coc)
    except (ValueError, OverflowError, ZeroDivisionError) as err:
        p.error(str(err))
    for name, x in res.items():
        print(f"{name:28} {x:.5f}")
```

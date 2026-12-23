# Studi gerak dan pilihan alat

## Sembilan studi visual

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

## Alur kerja Blender dan EffectCraft

### Siapkan aset di Blender

1. Gunakan [Blender](https://www.blender.org/) untuk membuat model pada ukuran nyata. Pisahkan bagian yang perlu dianimasikan secara mandiri. Untuk mixer, pisahkan panel, perangkat keras, fader aktif, indikator dan jari. Gabungkan komponen diam bila tidak mengganggu oklusi.
2. Tempatkan titik putar pada poros mekanis atau sendi. Catat satuan, orientasi sumbu, posisi awal dan nama model. Pertahankan acuan ini saat mengekspor ulang.
3. Pertahankan bentuk tiga dimensi, ketebalan, sisi belakang, normal dan UV. Uji tekstur pada sudut kamera paling ekstrem. Hindari menanam bayangan benda bergerak atau pantulan yang harus berubah ke dalam tekstur statis. Jika sebagian cahaya disimpan ke tekstur, periksa apakah pencahayaan berlipat atau terlihat menempel saat sudut berubah.
4. Simpan sumber statis yang bisa diedit. Ekspor GLB tanpa animasi shot. Uji model yang paling sulit sebelum mengekspor semuanya. Ukur kebutuhan memori dan waktu preview. Kurangi detail yang tidak terlihat dan pakai ulang aset identik bila perlu.

### Susun adegan di EffectCraft

1. Buat komposisi [EffectCraft](https://github.com/storytold/effectcraft) dengan rasio, resolusi, fps dan durasi sesuai brief. Pilih Advanced 3D untuk model GLB. Catat versi yang benar-benar dipakai.
2. Impor GLB sebagai layer model. Cocokkan skala dengan benda yang ukurannya diketahui. Periksa arah gerak, pivot, UV, transparansi dan urutan kedalaman. Pasang kamera utama di sini. Lakukan uji parallax dengan translasi menyamping.
3. Tandai antisipasi, kontak, tekanan, aksi utama, pelepasan dan jeda baca. Buat keyframe pada layer terkait. Susun kurva kecepatan dan lintasan dengan Graph Editor. Pilih jumlah keyframe secukupnya agar timing mudah direvisi.
4. Atur perpindahan fokus, pantulan, bayangan kontak dan animasi lampu mengikuti aksi. Periksa detail pada frame sebelum, tepat saat, dan setelah kontak. Bila ujung jari berbayang ganda, bandingkan hasil dengan shutter lebih pendek, jumlah sampel berbeda atau motion blur dimatikan pada layer bermasalah.
5. Pisahkan teks yang perlu direvisi dari model, kaca dan efek akhir. Simpan VO, musik, ambience dan foley di trek sendiri. Cocokkan bunyi kontak dengan marker visual. Kunci materi yang telah disetujui.
6. Gunakan preview setengah atau seperempat resolusi untuk menyusun timing. Periksa fokus, tepi, tekstur dan huruf pada resolusi penuh. Ekspor master langsung dari EffectCraft pada ukuran yang disepakati.

### Contoh teruji dari MIC 2 V2

Blender 4.3.2 menyimpan aset statis. EffectCraft 0.27.0 menjalankan komposisi 1080 × 1920, 30 fps, 3 detik. Contoh ini memakai 90 frame bernomor 0–89. Gunakan angkanya hanya untuk mempelajari ritme shot ini.

| Frame | Peristiwa | Yang diperiksa |
|---|---|---|
| 17–23 | Telunjuk menyentuh dan menekan cap | Bunyi sentuhan tepat waktu. Fader masih diam |
| 25–59 | Fader bergerak 55 mm hingga 0 dB | Ujung jari tetap menempel. Bayangan mengikuti cap |
| 62–73 | Jari terangkat dan fokus berpindah ke garis nol | Jari lain mengikuti dengan jeda. Angka terbaca |
| 74–89 | Penanda tetap pada nol | Tidak ada lompatan atau pantulan yang menutup angka |

Pada contoh ini, setiap jari memiliki transformasi terpisah dan telunjuk berubah skala sedikit saat menekan. Pose ruasnya tetap. Jika shot membutuhkan sendi yang menekuk sendiri, siapkan segmen berpivot di Blender, lalu uji hubungan induk–anak dan kontrol rotasi di EffectCraft. Periksa sambungan agar tidak terbuka ketika jari menekuk.

### Serahkan proyek yang dapat disunting

Sertakan `.ecproj`, sumber `.blend`, model, tekstur eksternal bila ada, audio dan lisensi yang diperlukan. Gunakan jalur relatif. Ekstrak paket ke folder baru dan pastikan media dimuat tanpa bergantung pada folder kerja lama. Pada salinan, geser satu keyframe dan pastikan timing bisa diubah tanpa membuka Blender. Bandingkan satu frame hasil ekspor dengan komposisi. Verifikasi durasi, jumlah frame, resolusi dan sinkronisasi audio.

## Karakter dan interaksi

Gunakan hanya modul yang dibutuhkan shot. Periksa halaman proyek, versi, lisensi kode, bobot model, basis tubuh, contoh dan hak orang yang terlihat secara terpisah. Simpan bukti sumber dan izin. Daftar ini merujuk dokumentasi, tanpa bundel model atau jaminan kompatibilitas.

| Sumber | Gunakan saat | Serah terima dan tes |
|---|---|---|
| [Humanoit](https://github.com/azakhary/humanoit) | Perlu membentuk wajah dan menyesuaikan pakaian di browser | Simpan proyek yang dapat diedit sebelum ekspor GLB atau OBJ. Uji siluet tiga perempat, lipatan bahu dan penetrasi kain saat pose berubah. Cek LICENSES.md untuk komponen lain. |
| [charbaby](https://github.com/directed-games/charbaby) | Perlu prototipe karakter ber-rig dari foto berizin | Eksperimental. Periksa kebutuhan komputasi dan platform sebelum memilih jalur lokal. Cek putaran model, bobot deformasi, bahu, rahang dan siku sebelum animasi. Jangan asumsikan struktur rig cocok. |
| [Mesh2Hair](https://github.com/vibegameengine/mesh-2-hair) | Rambut sculpt tampak seperti helm pada close-up | Periksa format GLB masukan, pemisahan kulit dan dukungan WebGPU. Uji groom Alembic .abc pada kulit kepala. Periksa skala, akar menempel, arah helai, tabrakan dan gerak susulan. |
| [Handcraft](https://github.com/kevintngo/handcraft) | Butuh acuan genggaman, tekan, lepas dan interaksi jari | Pilih gerak dari 64 animasi. Periksa versi Blender atau gunakan GLB dengan tangan referensi. Pelajari gerak pergelangan dan jari lalu atur ulang timing kontak di EffectCraft sesuai ukuran prop. Dari 60 ke 30 fps, ubah berdasarkan waktu. Event 0,6 detik tetap 0,6 detik. |

Untuk tangan yang menyentuh benda, tandai awal sentuh, kompresi, perpindahan beban dan lepas. Kunci titik genggam saat prop ikut tangan. Periksa dari kamera final dan samping. Saat jari melepas, beri bobot pada benda dan selisih waktu antarjari. Jika shot hanya butuh jari, prioritaskan rig tangan dan permukaan yang disentuh.

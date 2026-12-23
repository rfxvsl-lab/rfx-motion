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

## Pilih alat sesuai pekerjaan

- **[Blender](https://www.blender.org/)** untuk geometri, rig, simulasi, cahaya, kamera utama, bayangan dan kontak nyata. Keluarkan beauty serta matte yang dibutuhkan. Gunakan sekuens PNG transparan untuk pertukaran sederhana. Cek alpha, warna, fps dan nomor frame saat diimpor.
- **[EffectCraft](https://github.com/storytold/effectcraft)** untuk menyusun layer, menata teks dan mengedit kurva kecepatan secara visual. Status alpha saat ditinjau. Sebelum produksi, uji 2–3 detik yang memuat font sesungguhnya, matte, blur dan transparansi. Simpan, buka ulang lalu bandingkan preview dan ekspor. Catat versi. Jika hasil berbeda, render bagian rapuh di sumber. Jangan menjanjikan pertukaran proyek AE yang sempurna.
- **[Remotion](https://www.remotion.dev/)** untuk komposisi React, variasi harga dari data, bahasa, rasio dan render berulang. Kunci versi data dan font. Uji nominal terpanjang, label kosong dan angka desimal. Hindari memindahkan kamera hero yang sudah selesai ke alat kedua.

Tetapkan satu pemilik gerak tiap elemen. Setelah parallax dirender di Blender, jangan mengulangi dorongan kamera untuk semua layer di compositor. Selaraskan titik awal dengan satu penanda sinkron dan cocokan frame kontak. Baca lisensi versi yang dipakai untuk penggunaan komersial.

## Karakter dan interaksi

Gunakan hanya modul yang dibutuhkan shot. Periksa halaman proyek, versi, lisensi kode, bobot model, basis tubuh, contoh dan hak orang yang terlihat secara terpisah. Simpan bukti sumber dan izin. Daftar ini merujuk dokumentasi, tanpa bundel model atau jaminan kompatibilitas.

| Sumber | Gunakan saat | Serah terima dan tes |
|---|---|---|
| [Humanoit](https://github.com/azakhary/humanoit) | Perlu membentuk wajah dan menyesuaikan pakaian di browser | Simpan proyek yang dapat diedit sebelum ekspor GLB atau OBJ. Uji siluet tiga perempat, lipatan bahu dan penetrasi kain saat pose berubah. Cek LICENSES.md untuk komponen lain. |
| [charbaby](https://github.com/directed-games/charbaby) | Perlu prototipe karakter ber-rig dari foto berizin | Eksperimental. Periksa kebutuhan komputasi dan platform sebelum memilih jalur lokal. Cek putaran model, bobot deformasi, bahu, rahang dan siku sebelum animasi. Jangan asumsikan struktur rig cocok. |
| [Mesh2Hair](https://github.com/vibegameengine/mesh-2-hair) | Rambut sculpt tampak seperti helm pada close-up | Periksa format GLB masukan, pemisahan kulit dan dukungan WebGPU. Uji groom Alembic .abc pada kulit kepala. Periksa skala, akar menempel, arah helai, tabrakan dan gerak susulan. |
| [Handcraft](https://github.com/kevintngo/handcraft) | Butuh acuan genggaman, tekan, lepas dan interaksi jari | Pilih gerak dari 64 animasi. Periksa versi Blender atau gunakan GLB dengan tangan referensi. Retarget pergelangan dan jari, cocokkan ukuran prop serta event kontak. Dari 60 ke 30 fps, ubah berdasarkan waktu. Event 0,6 detik tetap 0,6 detik. |

Untuk tangan yang menyentuh benda, tandai awal sentuh, kompresi, perpindahan beban dan lepas. Kunci titik genggam saat prop ikut tangan. Periksa dari kamera final dan samping. Saat jari melepas, beri bobot pada benda dan selisih waktu antarjari. Jika shot hanya butuh jari, prioritaskan rig tangan dan permukaan yang disentuh.

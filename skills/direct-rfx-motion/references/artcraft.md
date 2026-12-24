# Alat ArtCraft

[ArtCraft](https://getartcraft.com/) adalah keluarga aplikasi kreatif sumber terbuka yang bisa dijalankan agent lewat CLI dan MCP. Buka rujukan ini saat shot butuh retouch, lettering vektor, mixing, potongan video, atau materi cetak. Animasi dan compositing tetap di EffectCraft, aset 3D tetap di Blender.

Diuji 24 Desember 2026 di Linux dengan potongan aset RFX Langit. Aplikasi ini berubah cepat dan masih tahap awal. Catat versi yang dipakai dan uji ulang jebakan di bawah bila versinya berbeda.

## Pilih alat

| Pekerjaan | Alat | Padanan umum | Versi teruji | File kerja |
|---|---|---|---|---|
| Masking, retouch, grading gambar | PhotoCraft | Photoshop | 0.24.6 | `.pcraft` atau `.psd` |
| Lettering, logo, ikon, ekor huruf | VectorCraft | Illustrator | 0.27.0 | `.vectorcraft` |
| Poster, brosur, materi cetak | DesignCraft | InDesign | 0.23.0 | `.designcraft` |
| Mixing VO, musik, ambience, foley | SoundCraft | Pro Tools | 0.21.0 | `.scraft` |
| Animasi, kamera, compositing, master | EffectCraft | After Effects | 0.27.0 | `.ecproj` |
| Potongan pendek, gabungan beberapa klip | FilmCraft | Premiere Pro | 0.21.1 | `.fcproj` |

Gunakan hanya alat yang dibutuhkan shot. Satu judul sederhana cukup layer teks di EffectCraft. Alat tidak menggantikan keputusan desain: ide, hierarki dan alasan gerak ditentukan lebih dulu.

## Serah terima ke EffectCraft

| Dari | Serahkan | Simpan sebagai sumber | Hasil uji |
|---|---|---|---|
| PhotoCraft | **PNG** dengan transparansi | `.pcraft` atau `.psd` berlayer | Piksel dan alpha sama dengan hasil PhotoCraft |
| VectorCraft | **SVG** dari huruf yang sudah menjadi outline, masuk lewat `edit.pasteSvg` | `.vectorcraft` dengan teks hidup | Bentuk masuk sebagai vektor |
| SoundCraft | **WAV** 24-bit, satu mix atau satu file per stem | `.scraft` beserta folder audionya | Selisih −134 dBFS dari penjumlahan manual, bounce ulang identik |
| Blender | **GLB** statis | `.blend` | Lihat alur Blender dan EffectCraft |
| EffectCraft ke FilmCraft | Master MP4 | `.ecproj` | Potongan 6 detik tepat per frame |

Bila klien harus mengubah stem di EffectCraft, serahkan stem terpisah, bukan satu mix. Jangan mengekspor ulang master lewat FilmCraft hanya untuk formalitas karena setiap ekspor mengompresi lagi.

## Jebakan yang sudah terbukti

| Gejala | Penyebab | Tindakan |
|---|---|---|
| Pinggiran putih di sekitar rambut | PSD diimpor ke EffectCraft sebagai footage | Serahkan PNG |
| Grading hilang | PSD atau `.pcraft` diimpor sebagai komposisi. Adjustment layer dilewati, dan pada PSD tanpa peringatan | Serahkan PNG, atau buat ulang grading di EffectCraft |
| Gambar buram | `.pcraft` sebagai footage memakai pratinjau tersimpan. Kanvas 4000 × 3000 masuk sebagai 1024 × 768 | Serahkan PNG, cocokkan ukuran setelah impor |
| Musik mengecil sejak awal | Angka polos pada posisi SoundCraft berarti sampel, bukan detik. `32.6` dibaca sebagai sampel ke-33 | Tulis `"0:32.600"`, lalu periksa nilai `at` pada hasil perintah |
| Huruf vektor hitam | Teks VectorCraft memakai warna bawaan | Panggil `paint.setFill` sebelum membuat outline |

Empat jebakan pertama tetap berstatus sukses di CLI. Status sukses bukan bukti hasil. Buka gambar atau ukur suaranya setelah setiap serah terima.

## Perintah teruji

Cari perintah dengan `<alat>-cli commands [filter]`. Baca parameternya sebelum memanggil, jangan menebak nama perintah.

Retouch tanpa merusak gambar asli. Adjustment dijepit ke layer di bawahnya supaya transparansi tetap utuh. Jalankan sekali untuk `.psd`, sekali untuk `.png`.

```sh
photocraft-cli run nara.png \
  --cmd layer.newAdjustmentLayer.curves --params '{"points":[[0,0],[70,52],[185,206],[255,255]],"name":"Kontras","clipToPrevious":true}' \
  --cmd layer.newAdjustmentLayer.colorBalance --params '{"midtones":[6,0,-8],"highlights":[10,2,-14],"name":"Hangat","clipToPrevious":true}' \
  --out nara-grade.psd
```

Lettering. Simpan versi teks hidup sebelum diubah menjadi outline.

```sh
vectorcraft-cli run \
  --cmd file.new --params '{"width":1000,"height":400,"units":"px","name":"Router"}' \
  --cmd text.create --params '{"x":60,"y":260,"text":"Router","size":220,"font":"Sansita Swashed","style":"Black"}' \
  --cmd paint.setFill --params '{"color":"#ffc928"}' \
  --cmd document.save --params '{"path":"router.vectorcraft"}' \
  --cmd type.createOutlines --params '{}' \
  --cmd document.export --params '{"path":"router.svg"}'
```

Mixing dengan musik memudar di akhir. Hasil bounce langsung melaporkan LUFS dan true peak.

```sh
soundcraft-cli run \
  --cmd 'file.import_audio={"paths":["vo.wav","musik.wav","sfx.wav"]}' \
  --cmd 'mix.volume={"tracks":["sfx"],"db":2}' \
  --cmd 'automation.set_point={"track":"musik","param":"volume","at":"0:32.600","value":0}' \
  --cmd 'automation.set_point={"track":"musik","param":"volume","at":"0:33.500","value":-30}' \
  --bounce mix.wav --save mix.scraft
```

Potongan pendek dari master. `potongan.jsonl` berisi satu perintah per baris.

```json
{"id":"file.newProject","params":{"name":"Potongan"}}
{"id":"file.import","params":{"paths":["master.mp4"]}}
{"id":"file.newSequence","params":{"name":"Potongan 6 detik","width":1080,"height":1920,"fps":30}}
{"id":"timeline.place","params":{"item":1,"track":"V1","seconds":0,"sourceIn":{"seconds":0},"duration":{"seconds":4}}}
{"id":"timeline.place","params":{"item":1,"track":"V1","seconds":4,"sourceIn":{"frame":846},"duration":{"seconds":2}}}
{"id":"file.saveAs","params":{"path":"potongan.fcproj"}}
```

```sh
filmcraft-cli run potongan.jsonl
filmcraft-cli --project potongan.fcproj export potongan.mp4 --range entire
```

Nilai `item` diambil dari hasil `file.import`. Periksa juga apakah narasi terpotong di tengah kata.

Poster A5 dengan bleed 3 mm. Ukuran di DesignCraft selalu dalam point, walau `units` milimeter.

```sh
designcraft-cli run \
  --cmd 'file.new={"width":419.53,"height":595.28,"units":"millimeters","facingPages":false,"margins":28,"bleed":8.5}' \
  --cmd 'file.place={"path":"nara.png","x":60,"y":190,"width":300,"embed":true}' \
  --cmd 'file.place={"path":"router.svg","x":45,"y":30,"width":330,"embed":true}' \
  --export poster.designcraft --export poster.pdf
```

## Sambungkan lewat MCP

Bila tool MCP sudah tersedia di sesi, pakai itu. Bila tidak, CLI memberi hasil yang sama. Keenam server menjawab daftar tool saat diuji tanpa membuka jendela aplikasi.

```json
{
  "mcpServers": {
    "photocraft": { "command": "photocraft-cli", "args": ["mcp"] },
    "vectorcraft": { "command": "vectorcraft-cli", "args": ["mcp", "--headless"] },
    "designcraft": { "command": "designcraft-cli", "args": ["mcp", "--automation-read-root", "/folder/proyek", "--automation-write-root", "/folder/proyek"] },
    "soundcraft": { "command": "soundcraft-cli", "args": ["mcp"] },
    "filmcraft": { "command": "filmcraft-cli", "args": ["mcp"] },
    "effectcraft": { "command": "effectcraft-cli", "args": ["mcp"] }
  }
}
```

DesignCraft menolak berjalan tanpa folder baca dan tulis. Ganti `/folder/proyek` dengan folder kerja, dan tulis jalur lengkap ke CLI bila tidak ada di PATH.

Pasang dari situs resmi atau halaman rilis GitHub `storytold`, lalu cocokkan checksum. Minta izin sebelum memasang di komputer pengguna. Bila satu alat tidak tersedia, sebutkan, lalu kerjakan bagian itu dengan alat lain yang hasilnya masih bisa disunting.

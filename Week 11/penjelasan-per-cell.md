# Penjelasan `tugas.ipynb` per Cell (bahasa awam)

Notebook ini berisi 27 cell. Urutannya sama dengan yang kamu lihat di Colab atau GitHub, dari atas ke bawah. Cell **teks** hanya berisi penjelasan, cell **kode** adalah yang benar-benar dijalankan komputer.

Bayangkan seluruh notebook ini seperti **lomba tebak jenis bunga** antara tiga "murid":
- **SimpleCNN**: murid baru yang belum pernah melihat gambar apa pun, belajar dari nol.
- **ResNet50**: murid senior yang sudah pernah belajar dari 1,28 juta gambar (ImageNet). Otaknya besar.
- **MobileNetV2**: murid senior juga, sudah belajar dari ImageNet, tapi otaknya kecil dan gesit.

Ketiganya diberi buku latihan yang sama (foto train), kuis yang sama (foto validation), dan ujian akhir yang sama (foto test).

---

## Cell 1 (teks): Judul dan daftar tugas
Berisi nama, NIM, dan 5 poin tugas dari dosen. Tidak ada yang dijalankan.

## Cell 2 (teks): Rencana Eksperimen
Tabel yang memperkenalkan tiga model di atas. Kalimat kuncinya: ketiga model memakai **data dan pembagian yang sama**, jadi kalau hasilnya berbeda, penyebabnya adalah metodenya, bukan datanya.

## Cell 3 (teks): Dataset
Menjelaskan dataset Flowers Recognition dari Kaggle: 4.317 foto bunga, 5 jenis (daisy, dandelion, rose, sunflower, tulip). Fotonya beragam, latar dan cahayanya berbeda-beda, jadi lebih sulit dari dataset batu-gunting-kertas minggu lalu.

## Cell 4 (kode): Persiapan alat
Ibaratnya mengeluarkan semua peralatan sebelum bekerja.
- `import ...`: memanggil "kotak perkakas" (library). `torch` dan `torchvision` untuk deep learning, `numpy` untuk angka, `matplotlib` untuk grafik, `sklearn` untuk menghitung nilai evaluasi.
- `SEED = 42`: mengunci "keacakan". Komputer sering memakai angka acak (misalnya mengacak data). Dengan seed yang sama, hasil acaknya selalu sama, jadi eksperimen bisa diulang dengan hasil yang sama.
- `device = ... "cuda" ...`: memilih memakai **GPU** kalau ada. GPU adalah kartu grafis yang bisa menghitung ribuan hal sekaligus, jadi training jauh lebih cepat daripada pakai CPU.

**Output:** `device: cuda` artinya GPU di Colab aktif.

## Cell 5 (kode): Unduh dan baca dataset
- Kalau folder bunga belum ada, kode ini **mengunduh file zip dari Kaggle** lalu mengekstraknya.
- Lalu kode membaca setiap foto dan mencatat dua hal: **lokasi file** (`paths`) dan **labelnya** (`labels`, berupa angka: daisy = 0, dandelion = 1, rose = 2, sunflower = 3, tulip = 4). Komputer lebih mudah bekerja dengan angka daripada kata.

**Output:** jumlah foto tiap kelas, total 4.317.

## Cell 6 (kode): Tampilkan contoh foto
Menampilkan 4 contoh foto untuk setiap kelas, supaya kita tahu datanya seperti apa. Tidak ada proses belajar di sini, hanya "melihat-lihat".

## Cell 7 (teks): Pembagian data dan preprocessing
Menjelaskan cara data dibagi dan disiapkan. Detailnya ada di cell berikutnya.

## Cell 8 (kode): Membagi data dan menyiapkan gambar
Cell ini agak panjang, isinya tiga hal:

**a. Membagi data menjadi 3 kelompok.**
- **Train (70%, 3.021 foto)**: buku latihan, dipakai untuk belajar.
- **Validation (15%, 648 foto)**: kuis harian, dipakai untuk mengecek kemajuan selama belajar.
- **Test (15%, 648 foto)**: ujian akhir, **tidak pernah dilihat** selama belajar. Nilai akhir diambil dari sini.
- `stratify=labels` artinya proporsi tiap jenis bunga dibuat sama di ketiga kelompok, supaya adil.

**b. Menyiapkan gambar (`transforms`).**
- `Resize` / `RandomResizedCrop(224)`: semua foto diubah ke ukuran **224 × 224 piksel**, karena model harus menerima ukuran yang seragam, dan 224 adalah ukuran standar model ImageNet.
- **Augmentasi** (khusus data train): foto diputar sedikit, dibalik kiri-kanan, dipotong, dan diubah kecerahannya secara acak. Tujuannya supaya model melihat variasi lebih banyak dan tidak sekadar menghafal foto. Seperti belajar mengenali wajah teman dari berbagai sudut.
- `Normalize(MEAN, STD)`: menyesuaikan angka warna piksel ke skala yang sama dengan yang dipakai saat model dilatih di ImageNet.

**c. `Dataset` dan `DataLoader`.**
- `FlowerDataset`: "petugas perpustakaan" yang mengambil satu foto beserta labelnya ketika diminta.
- `DataLoader`: "kurir" yang mengantar foto ke model dalam **batch**, yaitu rombongan 32 foto sekaligus, bukan satu per satu, supaya lebih cepat. `shuffle=True` mengacak urutan foto train setiap putaran.

**Output:** jumlah foto di train, validation, dan test per kelas.

## Cell 9 (teks): Definisi model
Menjelaskan ketiga model:
- **SimpleCNN**: tiga blok "lensa pendeteksi pola" (konvolusi), sama dengan minggu 9.
- **ResNet50**: 50 layer, punya "jalan pintas" (residual connection) supaya jaringan sedalam itu tetap bisa belajar.
- **MobileNetV2**: memakai cara konvolusi yang lebih hemat hitungan, sehingga kecil dan cepat.

## Cell 10 (kode): Membuat model
- `class SimpleCNN`: resep model dari nol. Setiap `block` berisi:
  - `Conv2d`: **konvolusi**, mencari pola kecil di gambar (garis, sudut, tekstur).
  - `BatchNorm2d`: merapikan angka supaya proses belajar stabil.
  - `ReLU`: membuang nilai negatif, membuat model bisa mempelajari pola yang rumit.
  - `MaxPool2d`: mengecilkan gambar dengan mengambil nilai terbesar, supaya ringan.
  - Di akhir ada `Linear(128, 5)`: "juri" yang memberi skor untuk 5 jenis bunga.
- `build_resnet50` dan `build_mobilenet_v2`: mengambil model yang **sudah pintar dari ImageNet** (`weights=...IMAGENET1K_V2`), lalu **mengganti layer terakhirnya**. Aslinya layer itu menebak 1.000 jenis benda, diganti menjadi 5 jenis bunga. Ibaratnya murid senior yang sudah pintar, cukup diberi tahu "sekarang pilihan jawabannya hanya 5 bunga ini".
- `CONFIGS`: pengaturan training tiap model:
  - SimpleCNN: `lr=1e-3` (0,001) dan 30 epoch.
  - ResNet50 dan MobileNetV2: `lr=1e-4` (0,0001) dan 10 epoch.

**Output:** jumlah parameter. **Parameter** adalah angka-angka yang dipelajari model, seperti "sel otak". SimpleCNN 94 ribu, MobileNetV2 2,2 juta, ResNet50 23,5 juta.

## Cell 11 (teks): Aturan training
Menjelaskan istilah training:
- **Loss (Cross-Entropy)**: angka yang menunjukkan **seberapa salah** tebakan model. Makin kecil makin bagus.
- **Optimizer (Adam)**: "pelatih" yang memperbaiki model sedikit demi sedikit agar loss turun.
- **Learning rate**: **besar langkah** perbaikan. Model dari nol butuh langkah besar. Model senior cukup langkah kecil, karena kalau langkahnya besar, pengetahuannya yang sudah bagus bisa rusak.
- **Epoch**: satu kali putaran membaca **seluruh** buku latihan.

## Cell 12 (kode): Fungsi training
Cell ini hanya **membuat fungsi** (resep), belum menjalankan apa-apa.
- `run_epoch`: menjalankan satu putaran. Untuk setiap rombongan 32 foto:
  1. Model menebak (`out = model(x)`).
  2. Hitung seberapa salah tebakannya (`loss`).
  3. Cari tahu bagian mana yang harus diperbaiki (`loss.backward()`, disebut **backpropagation**).
  4. Perbaiki model (`optimizer.step()`).
- `train_model`: mengulang `run_epoch` sebanyak jumlah epoch, lalu setiap epoch mengecek nilai di data validation (kuis). Model **menyimpan versi terbaiknya**, yaitu saat validation loss paling kecil. Di akhir, versi terbaik itulah yang dipakai, bukan versi terakhir.

## Cell 13, 14, 15 (kode): Melatih tiap model
Tiga cell ini yang benar-benar **melatih** model, satu cell per model. Setiap baris output adalah satu epoch:

```
Epoch 1 | train loss 0.6858 acc 0.785 | val loss 0.2778 acc 0.900
```
Artinya: di epoch 1, nilai salah di data latihan 0,6858 dengan akurasi 78,5%, dan di kuis (validation) nilai salahnya 0,2778 dengan akurasi 90%.

Yang terlihat dari output:
- **SimpleCNN**: naik pelan, setelah 30 epoch akurasi validation masih di sekitar 70%. Butuh 11,4 menit.
- **ResNet50**: epoch pertama langsung 90%, lalu sekitar 93 sampai 95%. Butuh 6,3 menit.
- **MobileNetV2**: epoch pertama 88,7%, lalu sekitar 92%. Butuh 4 menit.

## Cell 16 (kode): Grafik kurva training
Menggambar perjalanan belajar ketiga model: grafik **loss** (baris atas) dan **akurasi** (baris bawah) per epoch, untuk data train dan validation.
- Kalau garis train dan validation sama-sama rendah: **underfitting** (model belum mampu belajar). Ini yang terjadi pada SimpleCNN.
- Kalau garis train jauh lebih bagus daripada validation: **overfitting** (model menghafal, bukan memahami). Ini mulai terjadi pada ResNet50 setelah epoch 3.

## Cell 17 (teks): Rumus evaluasi
Menjelaskan 4 nilai yang diminta tugas. Contoh untuk kelas **rose**:
- **TP (True Positive)**: foto mawar yang ditebak mawar (benar).
- **FP (False Positive)**: foto bukan mawar yang ditebak mawar (salah tuduh).
- **FN (False Negative)**: foto mawar yang ditebak bukan mawar (terlewat).

Lalu:
- **Accuracy**: dari semua foto test, berapa persen yang ditebak benar.
- **Precision**: dari semua tebakan "mawar", berapa yang benar mawar. (Seberapa bisa dipercaya tebakannya.)
- **Recall**: dari semua foto mawar asli, berapa yang berhasil ditemukan. (Seberapa jarang yang terlewat.)
- **F1-score**: gabungan precision dan recall menjadi satu angka.
- **Macro average**: nilai tiap kelas dirata-rata, setiap jenis bunga dianggap sama penting.

## Cell 18 (kode): Menghitung nilai di data test
- `predict`: model menebak semua 648 foto test.
- `evaluate`: membuat **confusion matrix**, lalu menghitung TP, FP, FN, precision, recall, dan F1 **secara manual** untuk setiap kelas. Setelah itu hasilnya dicocokkan dengan perhitungan otomatis `scikit-learn` (`assert`). Kalau berbeda, program akan berhenti dengan error. Karena tidak error, berarti perhitungan manualnya benar.

**Output:** tabel per kelas untuk tiap model, misalnya SimpleCNN accuracy 0,6960, ResNet50 0,9367, MobileNetV2 0,9352.

## Cell 19 (kode): Classification report
Laporan yang sama, tapi dibuat otomatis oleh `scikit-learn` dalam format standar. Kolom `support` adalah jumlah foto test di kelas tersebut. Baris `macro avg` adalah rata-rata semua kelas.

## Cell 20 (kode): Gambar confusion matrix
Tiga tabel kotak, satu per model.
- **Baris** = jenis bunga sebenarnya, **kolom** = tebakan model.
- Angka di **diagonal** (kiri atas ke kanan bawah) = tebakan benar. Makin gelap makin banyak.
- Angka **di luar diagonal** = kesalahan. Contoh: di SimpleCNN, baris `rose` kolom `tulip` berisi 42, artinya 42 foto mawar ditebak tulip.

## Cell 21 (teks): Judul bagian Perbandingan Hasil

## Cell 22 (kode): Tabel ringkasan
Mengumpulkan semua hasil ke satu tabel: metode, jumlah parameter, epoch, learning rate, waktu training, accuracy, precision, recall, dan F1. **Ini tabel paling penting untuk ditunjukkan saat presentasi.**

## Cell 23 (kode): Grafik batang metrik
Tabel di atas dalam bentuk grafik batang. Abu-abu = SimpleCNN, hijau = ResNet50, oranye = MobileNetV2. Terlihat batang SimpleCNN jauh lebih pendek.

## Cell 24 (kode): Contoh hasil tebakan
Menampilkan 8 foto test acak beserta label aslinya dan tebakan ketiga model. Judul **hijau** jika semua model benar, **merah** jika ada yang salah (ditandai "(salah)").

## Cell 25 (teks): Report perbandingan metode
Tabel yang membandingkan training from scratch dan transfer learning dari sisi bobot awal, learning rate, kebutuhan data, ukuran model, kelebihan, dan kekurangan. Juga hubungan dengan minggu 9: arsitektur yang sama mendapat 99,09% di batu-gunting-kertas, tapi hanya 69,60% di foto bunga.

## Cell 26 (kode): Ringkasan otomatis
Kode yang menulis kalimat ringkasan **langsung dari angka hasil**, misalnya model mana yang terbaik dan selisihnya. Tujuannya supaya angka di ringkasan pasti sama dengan hasil asli, tidak diketik ulang secara manual.

## Cell 27 (teks): Kesimpulan
Lima poin kesimpulan:
1. Transfer learning jauh lebih unggul (sekitar 93% dibanding 69,60%), padahal epoch-nya lebih sedikit dan waktunya lebih singkat.
2. SimpleCNN mengalami underfitting: modelnya terlalu kecil untuk foto yang beragam.
3. ResNet50 dan MobileNetV2 hampir sama (selisih 1 foto dari 648). MobileNetV2 paling efisien karena 10 kali lebih kecil.
4. Rose dan tulip paling sering tertukar, dandelion paling mudah.
5. Training from scratch cocok untuk data sederhana dan seragam. Untuk foto yang beragam, transfer learning lebih tepat.

---

## Kamus singkat

| Istilah | Arti sederhana |
|---|---|
| Model | "Otak" yang belajar menebak jenis bunga |
| Parameter / bobot | Angka-angka di dalam otak yang berubah saat belajar |
| Training | Proses belajar dari data train |
| Epoch | Satu putaran membaca seluruh data train |
| Batch | Rombongan foto (32) yang diproses sekaligus |
| Loss | Seberapa salah tebakan model, makin kecil makin bagus |
| Learning rate | Besar langkah perbaikan saat belajar |
| Optimizer (Adam) | "Pelatih" yang memperbaiki model berdasarkan loss |
| Backpropagation | Cara mencari bagian model mana yang harus diperbaiki |
| Augmentasi | Memvariasikan foto latihan (diputar, dibalik) agar model tidak menghafal |
| Pretrained / ImageNet | Model yang sudah belajar dari 1,28 juta gambar 1.000 kelas |
| Fine-tuning | Melatih ulang model pretrained sedikit demi sedikit untuk tugas baru |
| Underfitting | Model belum mampu belajar, nilai latihan dan ujian sama-sama rendah |
| Overfitting | Model menghafal latihan, nilai latihan jauh lebih tinggi dari ujian |
| GPU | Kartu grafis yang membuat training jauh lebih cepat |

# Panduan Presentasi Week 11: Training from Scratch vs Transfer Learning

**Faizal Deshta Nugraha · NIM 2340506065**
Durasi target: 5 sampai 7 menit. Bawakan langsung dari `tugas.ipynb` (buka di GitHub atau Colab, semua output sudah tersimpan).

---

## Bagian A. Naskah per bagian notebook

Setiap bagian berisi: apa yang ditampilkan di layar, lalu apa yang diucapkan. Tidak perlu dihafal kata per kata, cukup pahami alurnya.

### 1. Pembuka (sekitar 30 detik)
**Tampilkan:** judul notebook dan daftar tugas di paling atas.

> Selamat pagi/siang. Saya Faizal Deshta Nugraha, NIM 2340506065. Tugas minggu ini membandingkan dua cara melatih model klasifikasi gambar: training from scratch, yaitu melatih model dari bobot acak, dan transfer learning, yaitu memakai model yang sudah dilatih sebelumnya di ImageNet. Saya membandingkan CNN dari tugas minggu 9 dengan dua model transfer learning, ResNet50 dan MobileNetV2.

### 2. Rencana eksperimen dan dataset (sekitar 1 menit)
**Tampilkan:** tabel "Rencana Eksperimen", lalu scroll ke bagian Dataset dan gambar contoh bunga.

> Supaya perbandingannya adil, ketiga model dilatih dan diuji pada data dan pembagian yang sama. Datasetnya Flowers Recognition dari Kaggle, berisi 4.317 foto bunga dengan 5 kelas: daisy, dandelion, rose, sunflower, dan tulip. Saya pilih dataset ini karena fotonya beragam, latar dan pencahayaannya berbeda-beda. Ini beda dengan dataset Rock-Paper-Scissors di minggu 9 yang latarnya hijau seragam.
>
> Datanya dibagi 70% train, 15% validation, dan 15% test, jadi ada 3.021 foto train dan 648 foto test. Semua gambar diubah ke ukuran 224 kali 224 piksel, dan data train diberi augmentasi seperti flip, rotasi, dan perubahan kecerahan.

### 3. Model yang dibandingkan (sekitar 1 menit)
**Tampilkan:** bagian "2. Definisi Model" dan output jumlah parameter.

> Model pertama adalah SimpleCNN, arsitektur yang sama dengan minggu 9: tiga blok konvolusi dengan 32, 64, dan 128 filter. Semua bobotnya mulai dari acak, dan jumlah parameternya sekitar 94 ribu.
>
> Model kedua ResNet50, model besar dengan 50 layer dan sekitar 23,5 juta parameter. Model ketiga MobileNetV2, model ringan untuk perangkat mobile dengan sekitar 2,2 juta parameter. Dua model ini sudah dilatih di ImageNet, yaitu 1,28 juta gambar dengan 1.000 kelas. Yang saya lakukan adalah mengganti layer terakhirnya dari 1.000 kelas menjadi 5 kelas bunga, lalu melatih ulang seluruh jaringan dengan learning rate kecil. Proses ini disebut fine-tuning.
>
> SimpleCNN dilatih 30 epoch dengan learning rate 0,001. Model transfer learning cukup 10 epoch dengan learning rate 0,0001, karena bobotnya sudah bagus dan hanya perlu disesuaikan sedikit.

### 4. Kurva training (sekitar 45 detik)
**Tampilkan:** grafik kurva loss dan accuracy ketiga model.

> Di grafik ini terlihat bedanya. ResNet50 dan MobileNetV2 sudah mencapai akurasi validation sekitar 89 sampai 90 persen di epoch pertama. Sebaliknya, SimpleCNN naik pelan dan sampai epoch 30 akurasi validation-nya masih naik turun di sekitar 61 sampai 72 persen. Artinya SimpleCNN mengalami underfitting: modelnya terlalu kecil untuk mempelajari variasi foto bunga dari nol.
>
> Di ResNet50 juga terlihat gejala overfitting: akurasi train hampir 99 persen, tetapi validation loss terendahnya sudah tercapai di epoch 3. Karena itu yang dipakai untuk evaluasi adalah bobot dengan validation loss terendah, bukan bobot epoch terakhir.

### 5. Hasil evaluasi (sekitar 1,5 menit)
**Tampilkan:** tabel "5. Perbandingan Hasil", lalu grafik batang metrik.

> Ini hasil pada 648 gambar test. ResNet50 mendapat akurasi 93,67 persen dengan F1-score 0,9368. MobileNetV2 hampir sama, akurasi 93,52 persen dengan F1 0,9343. Sedangkan SimpleCNN from scratch hanya 69,60 persen dengan F1 0,6894.
>
> Jadi transfer learning unggul sekitar 24 poin persen, padahal hanya dilatih 10 epoch, dan waktu training-nya juga lebih cepat: ResNet50 6,3 menit, MobileNetV2 4 menit, sementara SimpleCNN 11,4 menit.
>
> Accuracy, precision, recall, dan F1 saya hitung manual dari confusion matrix, lalu saya cocokkan dengan scikit-learn, dan hasilnya sama.

### 6. Confusion matrix (sekitar 45 detik)
**Tampilkan:** tiga confusion matrix berdampingan.

> Dari confusion matrix, kesalahan paling sering adalah mawar tertukar dengan tulip. Pada SimpleCNN, 42 dari 117 foto mawar ditebak sebagai tulip. Di ResNet50 kesalahan terbesarnya juga mawar ke tulip, 13 foto. Kedua bunga ini memang mirip warna dan bentuk kelopaknya. Kelas yang paling mudah adalah dandelion, recall-nya di atas 98 persen untuk kedua model transfer learning.

### 7. Kesimpulan (sekitar 1 menit)
**Tampilkan:** bagian "c. Kesimpulan" di paling bawah.

> Kesimpulannya ada tiga. Pertama, transfer learning jauh lebih baik dari training from scratch untuk dataset foto yang beragam dengan jumlah beberapa ribu gambar. Kedua, ResNet50 dan MobileNetV2 hasilnya hampir sama, selisihnya hanya 1 gambar dari 648, padahal ResNet50 sepuluh kali lebih besar. Jadi untuk kasus ini MobileNetV2 adalah pilihan paling efisien. Ketiga, arsitektur SimpleCNN yang sama bisa mencapai 99,09 persen di Rock-Paper-Scissors minggu lalu tapi hanya 69,60 persen di sini. Jadi training from scratch masih cocok untuk data yang seragam dan sederhana, tapi untuk data yang lebih beragam, transfer learning lebih tepat.
>
> Sekian presentasi dari saya, terima kasih.

---

## Bagian B. Penjelasan konsep (untuk dipahami, bukan dibacakan)

**Transfer learning.** Memakai model yang sudah dilatih di dataset besar (di sini ImageNet) sebagai titik awal. Layer-layer awal model itu sudah bisa mendeteksi tepi, tekstur, dan bentuk, dan fitur seperti itu berguna untuk hampir semua gambar. Kita hanya perlu menyesuaikannya ke tugas baru.

**Fine-tuning vs feature extraction.** Ada dua cara transfer learning. *Feature extraction*: bobot pretrained dibekukan, hanya layer terakhir yang dilatih. *Fine-tuning*: seluruh jaringan ikut dilatih dengan learning rate kecil. Notebook ini memakai fine-tuning.

**Kenapa learning rate transfer learning lebih kecil (0,0001).** Bobot ImageNet sudah bagus. Kalau langkah update-nya besar, fitur yang sudah dipelajari bisa rusak. Langkah kecil hanya menggeser sedikit.

**ResNet50.** Punya *residual connection*: output sebuah blok adalah `x + F(x)`, jadi input dilewatkan langsung lewat jalan pintas. Ini membuat jaringan yang sangat dalam tetap bisa dilatih karena gradien tidak hilang.

**MobileNetV2.** Memakai *depthwise separable convolution*: konvolusi dipecah menjadi konvolusi per kanal lalu konvolusi 1×1. Jumlah perhitungan dan parameternya jauh lebih sedikit, jadi cocok untuk HP dan perangkat kecil.

**Underfitting vs overfitting.** Underfitting: model belum mampu mempelajari data, akurasi train dan validation sama-sama rendah (SimpleCNN, train sekitar 71%). Overfitting: model hafal data train tapi kurang bagus di data baru, akurasi train jauh di atas validation (ResNet50 setelah epoch 3, train 99%, validation sekitar 93 sampai 95%).

**Macro average.** Precision, recall, dan F1 dihitung per kelas dulu, lalu dirata-rata tanpa bobot. Setiap kelas dianggap sama penting, walaupun jumlah fotonya berbeda (dandelion 158 foto test, sunflower 110).

**Cara membaca confusion matrix.** Baris adalah label asli, kolom adalah prediksi. Angka di diagonal adalah prediksi benar. Angka di luar diagonal adalah kesalahan: baris `rose`, kolom `tulip` berarti foto mawar yang ditebak tulip.

---

## Bagian C. Pertanyaan yang mungkin muncul

**Kenapa semua gambar diubah ke 224 × 224?**
Itu ukuran input standar model ImageNet, termasuk ResNet50 dan MobileNetV2. SimpleCNN juga diberi ukuran yang sama supaya perbandingannya adil.

**Apakah perbandingannya adil kalau epoch dan learning rate berbeda?**
Data, pembagian, ukuran input, dan augmentasinya sama. Epoch dan learning rate memang dibedakan karena itu pengaturan yang umum untuk masing-masing metode: model dari nol butuh langkah besar dan waktu lebih lama, model pretrained butuh langkah kecil. Bahkan dengan 30 epoch, SimpleCNN tetap jauh di bawah.

**Kalau SimpleCNN dilatih lebih lama, apakah bisa menyusul?**
Mungkin naik sedikit, tapi dari kurvanya akurasi validation sudah mendatar di sekitar 70%. Masalah utamanya kapasitas model yang kecil dan data yang hanya 3.021 foto train, bukan jumlah epoch. Ini belum saya uji, jadi jawabannya perkiraan dari kurva.

**Kenapa tidak membekukan (freeze) layer pretrained?**
Saya memakai fine-tuning seluruh jaringan karena biasanya memberi hasil lebih baik untuk dataset yang ukurannya ribuan gambar. Cara freeze lebih cepat, tapi tidak saya bandingkan di tugas ini.

**ResNet50 lebih bagus dari MobileNetV2?**
Secara angka ResNet50 sedikit lebih tinggi, tapi selisihnya hanya 1 gambar dari 648. Ini dari satu kali training dengan satu seed, jadi selisih sekecil itu belum bisa dibilang ResNet50 lebih baik. Yang jelas, MobileNetV2 jauh lebih kecil dan lebih cepat.

**Kenapa pakai bobot dengan validation loss terendah?**
Supaya yang dipakai adalah kondisi model sebelum mulai overfitting. Data test tidak dipakai untuk memilih bobot, jadi hasil test tetap jujur.

**Kenapa mawar sering tertukar dengan tulip?**
Warna (merah, merah muda, kuning) dan bentuk kuncup kelopaknya mirip, terutama kalau difoto dari samping atau dari jauh.

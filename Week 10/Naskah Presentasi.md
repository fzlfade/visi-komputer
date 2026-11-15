# Naskah Video Presentasi: Deep Learning & CNN

**Faizal Deshta Nugraha · 2340506065 · Computer Vision (TFP505), Universitas Tidar**

Slide: `Presentasi Deep Learning dan CNN.pptx` (27 slide). Naskah ini juga ada di *speaker notes* setiap slide.

Panjang naskah: 2688 kata, sekitar **18–22 menit** jika dibaca dengan tempo santai (125–150 kata per menit). Syarat minimal 15 menit.

## Tips rekaman

- Di PowerPoint (Microsoft 365): **Record → From Beginning**. Kamera wajah tampil di pojok, dan naskah dari speaker notes bisa dibaca lewat tampilan *Teleprompter*. Hasilnya diekspor lewat **Export → MP4**.
- Alternatif: OBS Studio dengan sumber *Display Capture* (slide) dan *Video Capture Device* (webcam) diletakkan di pojok kanan bawah.
- Unggah ke Google Drive (akses: *Anyone with the link*) atau YouTube (*Unlisted*), lalu kumpulkan tautannya.

## Slide 1: Judul

Halo semuanya, selamat datang di video presentasi saya. Perkenalkan, nama saya Faizal Deshta Nugraha, dengan NIM 2340506065, mahasiswa mata kuliah Computer Vision di Universitas Tidar. Pada video ini saya akan membahas dua topik utama. Yang pertama adalah cara kerja deep learning, termasuk jenis-jenis layer, activation function, dan optimizer. Yang kedua adalah cara kerja dan prinsip kerja Convolutional Neural Network atau CNN, yaitu arsitektur deep learning yang paling banyak dipakai untuk mengolah citra. Materi ini saya susun dengan merujuk pada materi pertemuan 9 tentang Basic Deep Learning, dan di akhir saya akan menunjukkan contoh nyata CNN yang saya latih sendiri pada tugas minggu lalu.

## Slide 2: Alur presentasi

Berikut alur presentasi hari ini. Bagian pertama membahas deep learning: mulai dari pengertiannya dan posisinya di antara artificial intelligence dan machine learning, bagaimana sebuah neuron bekerja, bagaimana jaringan dilatih, lalu jenis-jenis layer, activation function, loss function, dan optimizer. Bagian kedua membahas CNN: mengapa kita membutuhkan CNN untuk citra, arsitekturnya, operasi konvolusi dan pooling, lapisan fully connected dan softmax, prinsip kerja CNN, kemudian studi kasus klasifikasi gambar batu, gunting, dan kertas. Terakhir saya tutup dengan kesimpulan.

## Slide 3: Bagian 1: Deep Learning

Kita mulai dari bagian pertama, yaitu deep learning. Sebelum masuk ke detail teknis, mari kita pahami dulu apa itu deep learning dan apa bedanya dengan machine learning biasa.

## Slide 4: AI, machine learning, deep learning

Deep learning adalah bagian dari machine learning, dan machine learning sendiri adalah bagian dari artificial intelligence. Artificial intelligence adalah kemampuan mesin untuk meniru perilaku manusia dan mengambil keputusan secara cerdas. Machine learning adalah kemampuan mesin untuk belajar sendiri dari data tanpa diprogram secara eksplisit. Lalu deep learning adalah machine learning yang menggunakan jaringan saraf tiruan, atau artificial neural network, dengan banyak lapisan. Kata deep atau dalam merujuk pada banyaknya lapisan tersebut. Dengan banyak lapisan, model mampu mempelajari pola dan representasi yang kompleks dari data dalam jumlah besar. Contoh deep learning yang sering kita temui sehari-hari antara lain pengenalan wajah di ponsel, rekomendasi video, penerjemah otomatis, hingga mobil otonom.

## Slide 5: Machine learning vs deep learning

Perbedaan utama machine learning dan deep learning ada pada ekstraksi fitur. Pada machine learning klasik, misalnya untuk mengenali mobil, kita sebagai manusia harus menentukan fiturnya terlebih dahulu, misalnya bentuk, warna, tekstur, atau tepi. Fitur itu lalu diberikan ke algoritma klasifikasi seperti SVM atau KNN. Sedangkan pada deep learning, ekstraksi fitur dan klasifikasi dilakukan sekaligus oleh jaringan. Kita cukup memberikan gambar mentah, dan jaringan akan belajar sendiri fitur apa yang penting. Konsekuensinya, deep learning biasanya membutuhkan data yang lebih banyak dan daya komputasi yang lebih besar, misalnya GPU atau TPU. Sebagai contoh, pada pertemuan 5 kita mendeteksi parasit dengan thresholding warna HSV, dan nilai ambangnya kita tentukan sendiri secara manual. Dengan deep learning, aturan seperti itu dipelajari langsung dari contoh-contoh data yang sudah diberi label.

## Slide 6: Neuron

Unit terkecil dari jaringan saraf tiruan adalah neuron, atau perceptron. Cara kerjanya sederhana. Neuron menerima beberapa input, misalnya x1, x2, dan x3. Setiap input dikalikan dengan bobot atau weight, yaitu w1, w2, dan w3. Bobot menunjukkan seberapa penting input tersebut. Hasil perkaliannya dijumlahkan, lalu ditambah bias, sehingga kita mendapat nilai z. Terakhir, nilai z dilewatkan ke sebuah activation function untuk menghasilkan output. Sebagai contoh sederhana, misalkan x1 bernilai 2 dengan bobot 0,5, x2 bernilai 1 dengan bobot minus 1, x3 bernilai 3 dengan bobot 0,2, dan biasnya 0,1. Maka z sama dengan 1 dikurangi 1 ditambah 0,6 ditambah 0,1, yaitu 0,7. Jika activation function-nya ReLU, outputnya tetap 0,7. Weight dan bias inilah yang disebut parameter, dan nilainya yang akan dipelajari selama proses training.

## Slide 7: Arsitektur jaringan

Neuron-neuron tersebut kemudian disusun berlapis-lapis membentuk jaringan. Lapisan pertama adalah input layer, yang menerima data mentah, misalnya nilai piksel gambar. Di tengah ada satu atau lebih hidden layer, yang bertugas mengubah data secara bertahap untuk mengekstraksi fitur. Semakin dalam lapisannya, semakin abstrak fitur yang dipelajari. Lapisan terakhir adalah output layer, yang menghasilkan prediksi, misalnya probabilitas setiap kelas. Pada jaringan seperti ini, setiap neuron terhubung ke semua neuron di lapisan berikutnya, sehingga disebut fully connected. Jika hidden layer-nya banyak, jaringan inilah yang kita sebut deep neural network.

## Slide 8: Siklus training

Lalu bagaimana jaringan belajar? Prosesnya berupa siklus yang diulang terus. Langkah pertama adalah forward pass: data dimasukkan ke jaringan dan mengalir dari input sampai output menghasilkan prediksi. Langkah kedua adalah menghitung loss, yaitu seberapa jauh prediksi dari label yang benar. Langkah ketiga adalah backpropagation: menggunakan aturan rantai atau chain rule pada turunan, kita menghitung gradien, yaitu seberapa besar kontribusi setiap bobot terhadap error, mulai dari layer output mundur ke layer input. Langkah keempat adalah update bobot menggunakan optimizer. Satu kali putaran seluruh data training disebut satu epoch, dan proses ini diulang selama banyak epoch sampai loss-nya kecil dan stabil. Dalam praktiknya, data tidak dimasukkan sekaligus, melainkan dalam kelompok kecil yang disebut mini-batch, misalnya 32 gambar. Setiap mini-batch menjalani keempat langkah ini, sehingga dalam satu epoch bobot diperbarui berkali-kali.

## Slide 9: Loss function dan gradient descent

Mari kita lihat lebih detail. Loss function mengukur kesalahan model. Untuk regresi, biasanya dipakai Mean Squared Error, yaitu rata-rata kuadrat selisih antara nilai asli dan prediksi. Untuk klasifikasi, dipakai Cross-Entropy, yang memberi hukuman besar ketika model sangat yakin tetapi salah. Setelah loss diketahui, bobot diperbarui dengan gradient descent menggunakan rumus: w baru sama dengan w lama dikurangi eta dikali gradien loss terhadap w. Eta adalah learning rate, yaitu besar langkahnya. Bayangkan kita sedang menuruni bukit dalam keadaan gelap: kita melangkah ke arah yang paling menurun sampai tiba di titik terendah. Jika langkahnya terlalu kecil, training sangat lambat. Jika terlalu besar, kita bisa melompati titik minimum dan training menjadi tidak stabil.

## Slide 10: Jenis dan tipe layer

Selanjutnya, jenis dan tipe layer pada deep learning. Pertama, dense atau fully connected layer, di mana setiap neuron terhubung ke semua neuron di layer sebelumnya; biasanya dipakai di bagian akhir untuk klasifikasi. Kedua, convolutional layer, yang mengekstraksi fitur spasial dari gambar menggunakan filter. Ketiga, pooling layer, yang memperkecil ukuran feature map. Keempat, flatten layer, yang mengubah data multidimensi menjadi vektor satu dimensi. Kelima, dropout, yang mematikan sebagian neuron secara acak saat training untuk mencegah overfitting. Keenam, batch normalization, yang menormalkan output layer agar training lebih stabil dan cepat. Ketujuh, recurrent layer seperti RNN dan LSTM, untuk data berurutan seperti teks dan suara. Dan kedelapan, embedding dan attention layer, yang banyak dipakai pada model bahasa seperti Transformer. Tidak semua layer dipakai bersamaan; kombinasinya bergantung pada jenis data. Untuk gambar, kombinasi yang umum adalah convolutional layer, batch normalization, dan pooling yang diulang beberapa kali, lalu dense layer di bagian akhir.

## Slide 11: Activation function

Sekarang activation function. Mengapa kita membutuhkan activation function? Tanpanya, setumpuk layer apa pun hanya akan menjadi satu fungsi linear, sehingga jaringan tidak bisa mempelajari pola yang kompleks. Activation function memberikan sifat non-linear. Di slide ini ada empat fungsi yang paling umum. Sigmoid mengubah input menjadi nilai antara 0 dan 1. Tanh bentuknya mirip, tetapi rentangnya antara minus 1 dan 1 dan berpusat di nol. ReLU sangat sederhana: jika input negatif, outputnya nol; jika positif, outputnya sama dengan input. Lalu Leaky ReLU, yang untuk input negatif tetap memberikan nilai kecil, bukan nol.

## Slide 12: Perbandingan activation function

Tabel ini merangkum kapan setiap fungsi dipakai. Sigmoid cocok untuk output klasifikasi biner, tetapi jika dipakai di hidden layer rentan terhadap vanishing gradient, yaitu gradien menjadi sangat kecil sehingga layer-layer awal sulit belajar. Tanh lebih baik dari sigmoid karena berpusat di nol, tetapi masih bisa mengalami vanishing gradient. ReLU adalah pilihan default untuk hidden layer karena perhitungannya cepat dan mengurangi vanishing gradient, tetapi neuron bisa mati jika selalu menerima input negatif. Leaky ReLU mengatasi masalah tersebut. Terakhir, softmax dipakai di output layer untuk klasifikasi multi-kelas, karena mengubah skor menjadi probabilitas yang jumlahnya satu.

## Slide 13: Optimizer

Berikutnya optimizer, yaitu algoritma yang menentukan bagaimana bobot diperbarui berdasarkan gradien. Yang paling dasar adalah SGD, Stochastic Gradient Descent, yang memperbarui bobot menggunakan gradien dari sebagian kecil data, atau mini-batch. Kelemahannya, jalurnya bisa zig-zag dan lambat. SGD dengan momentum mengatasinya dengan mengakumulasi arah gradien sebelumnya, seperti bola yang menggelinding dan memiliki inersia. RMSProp menyesuaikan learning rate untuk setiap parameter berdasarkan rata-rata kuadrat gradien, sehingga parameter yang gradiennya besar langkahnya diperkecil. Adam menggabungkan ide momentum dan RMSProp, ditambah koreksi bias, sehingga cepat konvergen dan stabil. Pada Adam ada dua nilai yang dilacak: rata-rata gradien, yang berperan seperti momentum, dan rata-rata kuadrat gradien, yang berperan seperti RMSProp. Nilai default-nya adalah beta1 sebesar 0,9 dan beta2 sebesar 0,999.

## Slide 14: Memilih optimizer

Bagaimana memilih optimizer? Adam adalah pilihan awal yang paling aman karena hampir selalu bekerja baik dengan nilai default, yaitu learning rate 0,001. Itu juga yang saya gunakan pada tugas minggu lalu. SGD dengan momentum sering dipakai pada model besar karena kadang menghasilkan generalisasi yang lebih baik, tetapi membutuhkan tuning learning rate yang lebih cermat. Selain itu ada AdaGrad yang cocok untuk data sparse, tetapi learning rate-nya terus mengecil, dan AdamW, yaitu varian Adam dengan weight decay yang banyak dipakai pada model modern. Apa pun optimizer-nya, learning rate tetap menjadi hyperparameter yang paling penting untuk diatur.

## Slide 15: Bagian 2: CNN

Masuk ke bagian kedua, yaitu Convolutional Neural Network atau CNN. CNN adalah jenis deep learning yang dirancang khusus untuk data berbentuk grid seperti gambar, dan menjadi dasar banyak aplikasi computer vision, mulai dari klasifikasi gambar, deteksi objek, sampai pengenalan wajah.

## Slide 16: Mengapa CNN

Mengapa tidak memakai jaringan fully connected biasa untuk gambar? Coba kita hitung. Sebuah gambar berwarna berukuran 224 kali 224 piksel memiliki 150.528 nilai input. Jika langsung dihubungkan ke satu hidden layer dengan 1.000 neuron, dibutuhkan sekitar 150 juta bobot hanya untuk satu layer. Itu sangat boros dan mudah overfitting. Selain itu, saat gambar diratakan menjadi vektor, informasi posisi antar-piksel yang berdekatan hilang. Bandingkan dengan convolutional layer berisi 64 filter berukuran 3 kali 3: hanya membutuhkan 1.792 parameter, dan struktur spasial gambar tetap terjaga.

## Slide 17: Arsitektur CNN

Ini adalah arsitektur umum CNN, sama seperti pada materi pertemuan 9. Gambar input masuk ke convolutional layer yang menghasilkan feature map, lalu diperkecil oleh pooling layer. Pasangan konvolusi dan pooling ini biasanya diulang beberapa kali, dan bagian ini disebut feature extraction. Setelah itu, feature map diratakan oleh flatten layer menjadi vektor, kemudian masuk ke fully connected layer untuk klasifikasi. Terakhir, softmax menghasilkan distribusi probabilitas untuk setiap kelas. Pada contoh ini, gambar tangan yang mengepal diprediksi sebagai rock dengan probabilitas tertinggi. Jadi ada pembagian peran yang jelas: bagian kiri bertugas memahami isi gambar, sedangkan bagian kanan bertugas mengambil keputusan berdasarkan fitur tersebut.

## Slide 18: Operasi konvolusi

Inti dari CNN adalah operasi konvolusi. Sebuah filter atau kernel, misalnya berukuran 3 kali 3, digeser di atas gambar. Pada setiap posisi, nilai piksel dikalikan dengan nilai kernel pada posisi yang sama, lalu semua hasilnya dijumlahkan menjadi satu angka. Pada contoh ini, kernel di tengah adalah detektor tepi vertikal. Area kiri atas gambar yang disorot dikalikan elemen demi elemen dengan kernel, dan jumlahnya adalah 8. Nilai ini menjadi isi pojok kiri atas feature map. Lalu kernel digeser satu langkah ke kanan dan proses diulang sampai seluruh gambar tercakup. Hasilnya adalah feature map yang menunjukkan di mana pola tepi tersebut muncul pada gambar. Nilainya besar ketika sisi kiri area lebih terang daripada sisi kanan, artinya di situ ada tepi vertikal.

## Slide 19: Stride, padding, dan ukuran output

Ada beberapa hyperparameter penting pada konvolusi. Pertama, ukuran filter, misalnya 3 kali 3 atau 5 kali 5. Kedua, stride, yaitu berapa piksel kernel bergeser setiap langkah; stride 2 membuat output kira-kira setengah ukurannya. Ketiga, padding, yaitu menambahkan piksel nol di tepi gambar agar ukuran output tidak menyusut. Ukuran output dapat dihitung dengan rumus: N dikurangi F ditambah 2P, dibagi S, lalu ditambah 1. Pada contoh tadi, input 5, filter 3, padding 0, stride 1, sehingga output berukuran 3 kali 3. Jika padding-nya 1, ukurannya tetap 5. Selain itu, satu layer biasanya memakai banyak filter sekaligus, misalnya 32 atau 64, dan setiap filter menghasilkan satu feature map sendiri. Pada model saya di minggu 9, misalnya, konvolusi memakai padding 1 sehingga ukurannya tidak berubah, dan pengecilan ukuran dilakukan oleh max pooling.

## Slide 20: Hierarki fitur

Yang menarik, nilai-nilai di dalam kernel tidak kita tentukan secara manual, seperti kernel sharpening atau deteksi tepi yang kita pakai di pertemuan-pertemuan sebelumnya. Nilai kernel dipelajari sendiri oleh jaringan melalui backpropagation. Hasilnya, CNN membangun fitur secara bertingkat. Layer awal belajar mendeteksi fitur sederhana seperti tepi dan garis. Layer tengah menggabungkannya menjadi tekstur dan bentuk. Layer yang lebih dalam mengenali bagian objek, misalnya jari atau kepalan tangan, dan akhirnya layer terakhir mengenali objek secara utuh.

## Slide 21: Pooling

Setelah konvolusi, biasanya ada pooling layer. Tujuannya memperkecil ukuran feature map sehingga komputasi lebih ringan, sekaligus membuat model lebih tahan terhadap pergeseran kecil. Yang paling umum adalah max pooling 2 kali 2 dengan stride 2. Feature map dibagi menjadi blok-blok 2 kali 2, lalu dari setiap blok hanya diambil nilai maksimumnya. Pada contoh ini, feature map 4 kali 4 menjadi 2 kali 2. Ada juga average pooling, yang mengambil nilai rata-rata dari setiap blok. Sebagai contoh, pada blok kiri atas terdapat nilai 1, 3, 4, dan 6, sehingga max pooling mengambil 6, sedangkan average pooling menghasilkan 3,5. Perlu dicatat, pooling tidak memiliki parameter yang dipelajari.

## Slide 22: Flatten, fully connected, softmax

Di bagian akhir, feature map hasil konvolusi dan pooling diratakan oleh flatten layer menjadi satu vektor panjang. Vektor ini masuk ke fully connected layer, yang menggabungkan semua fitur untuk mengambil keputusan dan menghasilkan skor mentah untuk setiap kelas, yang disebut logit. Softmax kemudian mengubah logit menjadi probabilitas dengan rumus di atas. Misalnya untuk gambar kepalan tangan, logit-nya minus 1,2 untuk paper, 3,1 untuk rock, dan minus 0,4 untuk scissors. Setelah softmax, probabilitasnya menjadi sekitar 1 persen, 96 persen, dan 3 persen, sehingga model memprediksi rock. Karena memakai fungsi eksponensial, softmax menonjolkan skor tertinggi: selisih logit yang tidak terlalu besar pun menghasilkan probabilitas yang sangat berbeda.

## Slide 23: Prinsip kerja CNN

Jadi, apa prinsip kerja yang membuat CNN begitu efektif? Ada empat. Pertama, local receptive field: setiap neuron hanya melihat area kecil dari gambar, karena piksel yang berdekatan saling berhubungan. Kedua, weight sharing: filter yang sama dipakai di seluruh posisi gambar, sehingga jumlah parameter jauh lebih sedikit. Ketiga, translation invariance: berkat konvolusi dan pooling, objek tetap dikenali meskipun posisinya bergeser. Keempat, hierarchical feature learning: fitur dipelajari bertingkat dari yang sederhana ke yang kompleks, dan semuanya dipelajari otomatis dari data. Keempat prinsip inilah yang membuat CNN mampu mencapai akurasi tinggi dengan jumlah parameter yang relatif kecil.

## Slide 24: Studi kasus: arsitektur

Sekarang contoh nyata. Pada tugas minggu 9, saya membuat CNN sederhana untuk mengklasifikasikan dataset Rock-Paper-Scissors dari Kaggle, berisi 2.188 gambar tangan dengan tiga kelas. Data dibagi menjadi 1.531 gambar training, 328 validasi, dan 329 test. Arsitekturnya terdiri dari tiga blok konvolusi dengan 32, 64, dan 128 filter, masing-masing diikuti batch normalization, ReLU, dan max pooling. Setelah itu ada global average pooling, dropout 0,3, dan fully connected layer ke tiga kelas. Totalnya hanya 94.083 parameter. Saya memakai global average pooling alih-alih flatten biasa, karena cara ini mengurangi jumlah parameter secara drastis dan membantu mencegah overfitting. Data training juga diberi augmentasi ringan seperti flip, rotasi, dan perubahan kecerahan. Model dilatih 25 epoch dengan optimizer Adam dan loss cross-entropy. Grafik di kanan menunjukkan loss turun dan akurasi naik dengan cepat, dan kurva validasi mengikuti kurva training, sehingga model tidak overfitting.

## Slide 25: Studi kasus: hasil

Hasilnya dievaluasi dengan empat metrik. Accuracy adalah persentase prediksi yang benar. Precision menjawab pertanyaan: dari semua gambar yang diprediksi sebagai suatu kelas, berapa yang benar. Recall menjawab: dari semua gambar suatu kelas, berapa yang berhasil dikenali. F1-score adalah rata-rata harmonik dari precision dan recall. Pada 329 gambar test, model mencapai akurasi 99,09 persen, dengan precision, recall, dan F1-score rata-rata sekitar 0,991. Dari confusion matrix terlihat hanya ada 3 kesalahan: satu paper diprediksi scissors, satu rock diprediksi scissors, dan satu scissors diprediksi rock. Hasil yang sangat tinggi ini juga dibantu oleh dataset yang seragam, karena semua foto memakai latar hijau dengan pencahayaan yang konsisten. Jadi jika diuji dengan foto berlatar berbeda, performanya kemungkinan akan menurun, dan hal itu bisa diatasi dengan data yang lebih beragam atau augmentasi yang lebih kuat.

## Slide 26: Kesimpulan

Sebagai kesimpulan. Pertama, deep learning adalah machine learning dengan jaringan saraf berlapis yang mempelajari fitur secara otomatis. Kedua, jaringan belajar melalui siklus forward pass, menghitung loss, backpropagation, dan update bobot. Ketiga, activation function memberi sifat non-linear, dengan ReLU sebagai pilihan default di hidden layer dan softmax di output layer. Keempat, optimizer seperti SGD, momentum, RMSProp, dan Adam menentukan cara bobot diperbarui, dan Adam adalah titik awal yang aman. Kelima, CNN adalah arsitektur khusus untuk gambar yang memakai konvolusi dan pooling, dengan prinsip local receptive field, weight sharing, dan pembelajaran fitur bertingkat, sehingga efisien dan sangat akurat untuk tugas computer vision.

## Slide 27: Penutup

Demikian presentasi saya mengenai deep learning dan Convolutional Neural Network. Referensi utama materi ini adalah slide pertemuan 9 mata kuliah Computer Vision, ditambah buku Deep Learning karya Goodfellow, Bengio, dan Courville, paper LeNet dari LeCun, serta paper optimizer Adam. Terima kasih atas perhatiannya, semoga bermanfaat.


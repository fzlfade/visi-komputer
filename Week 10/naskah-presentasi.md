# Naskah Video Presentasi Week 10

**Faizal Deshta Nugraha · NIM 2340506065**
Computer Vision (TFP505), Universitas Tidar

Topik: (1) cara kerja, jenis dan tipe layer, activation function, dan optimizer pada deep learning; (2) cara kerja dan prinsip kerja CNN.

Perkiraan durasi total: **21 menit** (2646 kata, dibaca sekitar 125 kata per menit). Naskah yang sama ada di speaker notes setiap slide.

---

## Slide 1: Judul
*Perkiraan 46 detik*

Halo, perkenalkan saya Faizal Deshta Nugraha, NIM 2340506065, dari mata kuliah Computer Vision, kelas TFP505, Universitas Tidar.

Di video ini saya akan menjelaskan dua hal. Pertama, cara kerja deep learning: bagaimana sebuah jaringan saraf tiruan belajar, jenis-jenis layer yang biasa dipakai, activation function, dan optimizer. Kedua, cara kerja dan prinsip kerja Convolutional Neural Network atau CNN, yaitu arsitektur yang paling sering dipakai untuk mengolah citra.

Supaya tidak terlalu abstrak, di bagian akhir saya akan menghubungkan semua konsep ini dengan model CNN yang saya buat sendiri di tugas minggu 9, yaitu klasifikasi gambar batu, gunting, dan kertas.

## Slide 2: Yang dibahas di video ini
*Perkiraan 37 detik*

Urutannya seperti ini. Bagian pertama dimulai dari posisi deep learning di antara AI dan machine learning, lalu neuron tiruan sebagai unit terkecil, dilanjutkan dengan proses training: forward pass, loss, backpropagation, dan update bobot. Setelah itu kita bahas jenis layer, activation function, dan optimizer.

Bagian kedua masuk ke CNN: kenapa citra butuh arsitektur khusus, operasi konvolusi, ReLU dan pooling, alur CNN dari input sampai output, lalu contoh nyata dari tugas minggu 9. Terakhir ada ringkasan dari seluruh materi.

## Slide 3: Bagian 1: Cara kerja deep learning
*Perkiraan 7 detik*

Kita masuk ke bagian pertama, yaitu cara kerja deep learning, mulai dari konsep dasarnya.

## Slide 4: Posisi deep learning
*Perkiraan 1,1 menit*

Kita mulai dari posisinya. Artificial intelligence adalah bidang yang paling luas, yaitu usaha membuat mesin bisa mengambil keputusan yang biasanya butuh kecerdasan manusia. Di dalamnya ada machine learning, di mana mesin belajar dari data dan tidak diprogram aturannya satu per satu. Deep learning adalah bagian dari machine learning yang memakai jaringan saraf tiruan dengan banyak layer. Dari banyaknya layer itulah muncul kata deep.

Perbedaan pentingnya ada di ekstraksi fitur. Pada machine learning klasik, misalnya untuk mengenali mobil, kita sendiri yang menentukan fiturnya, seperti tepi, warna, atau bentuk, lalu fitur itu diberikan ke classifier. Pada deep learning, ekstraksi fitur dan klasifikasi dilakukan oleh satu jaringan yang sama. Kita cukup memberi gambar dan labelnya, dan jaringan belajar sendiri fitur mana yang berguna.

Konsekuensinya, deep learning biasanya butuh data yang lebih banyak dan komputasi yang lebih besar, misalnya GPU.

## Slide 5: Neuron tiruan
*Perkiraan 1,6 menit*

Unit terkecil dari jaringan saraf tiruan adalah neuron. Cara kerjanya sederhana. Neuron menerima beberapa input, misalnya x satu, x dua, dan x tiga. Setiap input dikalikan dengan bobot atau weight, w satu, w dua, dan w tiga. Bobot ini menunjukkan seberapa penting input tersebut. Hasil perkaliannya dijumlahkan, lalu ditambah bias b. Jadi z sama dengan w satu x satu, ditambah w dua x dua, ditambah w tiga x tiga, ditambah b.

Nilai z ini belum menjadi output. Ia dimasukkan dulu ke activation function f, sehingga outputnya a sama dengan f dari z. Activation function inilah yang membuat jaringan bisa mempelajari pola yang tidak linear. Nanti akan kita bahas lebih detail.

Di sebelah kanan ada contoh angkanya. Input pertama 0,5 dengan bobot 0,4, hasilnya 0,2. Input kedua 1 dengan bobot minus 0,2, hasilnya minus 0,2. Ditambah bias 0,1, maka z sama dengan 0,1. Setelah lewat ReLU, outputnya tetap 0,1 karena nilainya positif.

Yang perlu diingat, bobot dan bias adalah parameter yang dipelajari. Saat jaringan baru dibuat, nilainya acak. Training pada dasarnya adalah mencari nilai bobot dan bias yang membuat prediksi jaringan sedekat mungkin dengan jawaban yang benar. Kalau neuron-neuron ini disusun berlapis dan saling terhubung, jadilah jaringan saraf tiruan.

## Slide 6: Proses training: empat langkah yang diulang
*Perkiraan 1,3 menit*

Lalu bagaimana jaringan belajar? Prosesnya berulang dalam empat langkah.

Langkah pertama, forward pass. Data masuk dari input layer, melewati hidden layer satu per satu, sampai menghasilkan prediksi di output layer.

Langkah kedua, menghitung loss. Prediksi dibandingkan dengan label yang benar menggunakan loss function. Untuk regresi biasanya dipakai Mean Squared Error, yaitu rata-rata kuadrat selisih antara prediksi dan nilai asli. Untuk klasifikasi biasanya dipakai Cross-Entropy, yang nilainya besar kalau model yakin pada jawaban yang salah. Semakin kecil loss, semakin bagus model.

Langkah ketiga, backpropagation. Dengan aturan rantai pada turunan, kita menghitung gradien loss terhadap setiap bobot, dari layer terakhir mundur ke layer pertama. Gradien ini memberi tahu arah: kalau bobot ini dinaikkan sedikit, apakah loss naik atau turun.

Langkah keempat, update bobot. Optimizer menggeser setiap bobot ke arah yang menurunkan loss.

Empat langkah ini diulang untuk setiap batch data. Satu putaran yang melewati seluruh data training disebut satu epoch. Training biasanya berjalan beberapa sampai ratusan epoch, sampai loss pada data validasi tidak turun lagi.

## Slide 7: Jenis layer berdasarkan posisinya
*Perkiraan 1,0 menit*

Sekarang soal layer. Kalau dilihat dari posisinya, ada tiga jenis.

Input layer menerima data mentah. Jumlah neuronnya mengikuti jumlah fitur. Misalnya untuk gambar grayscale berukuran 28 kali 28 piksel, ada 784 nilai input.

Hidden layer berada di tengah dan melakukan transformasi. Di sinilah fitur dipelajari. Jumlah hidden layer dan jumlah neuron di dalamnya kita tentukan sendiri sebagai hyperparameter.

Output layer menghasilkan jawaban akhir. Jumlah neuronnya mengikuti tugas: satu neuron untuk regresi atau klasifikasi biner, dan N neuron untuk klasifikasi dengan N kelas. Pada contoh di gambar ada tiga neuron output, misalnya untuk batu, gunting, dan kertas.

Sebuah jaringan umumnya disebut deep kalau hidden layer-nya lebih dari satu. Semakin banyak layer, semakin rumit pola yang bisa dipelajari, tetapi juga semakin banyak data dan waktu training yang dibutuhkan.

## Slide 8: Tipe layer berdasarkan cara kerjanya
*Perkiraan 1,5 menit*

Kalau dilihat dari cara kerjanya, ada banyak tipe layer. Saya ambil delapan yang paling sering ditemui.

Dense atau fully connected: setiap neuron terhubung ke semua neuron di layer sebelumnya. Biasanya dipakai di bagian akhir model sebagai classifier.

Convolutional layer: memakai kernel kecil yang digeser di atas data untuk mendeteksi pola lokal. Ini adalah inti dari CNN.

Pooling layer: memperkecil ukuran feature map, misalnya dengan mengambil nilai maksimum di setiap area kecil.

Flatten dan global average pooling: mengubah feature map yang berbentuk dua dimensi menjadi vektor, supaya bisa masuk ke dense layer.

Dropout: saat training, sebagian neuron dimatikan secara acak. Tujuannya supaya model tidak terlalu bergantung pada neuron tertentu, sehingga tidak overfitting.

Batch normalization: menormalkan keluaran layer pada setiap batch, sehingga training lebih stabil dan biasanya lebih cepat.

Recurrent layer seperti LSTM dan GRU: punya memori dari langkah sebelumnya, cocok untuk data berurutan seperti teks, suara, atau sinyal.

Attention: menghitung bagian input mana yang paling relevan satu sama lain. Layer ini menjadi dasar arsitektur Transformer.

Dalam satu model, tipe-tipe ini biasanya dikombinasikan. Tiga yang ditandai titik oranye akan muncul lagi di bagian CNN.

## Slide 9: Activation function
*Perkiraan 1,5 menit*

Berikutnya activation function. Kenapa dibutuhkan? Tanpa activation function, setiap layer hanya melakukan operasi linear, yaitu perkalian dan penjumlahan. Gabungan banyak operasi linear tetap linear, jadi seratus layer pun tidak lebih pintar dari satu layer. Activation function menambahkan non-linearitas sehingga jaringan bisa mempelajari pola yang rumit, seperti bentuk tangan pada foto.

Di grafik ini ada empat fungsi yang paling umum. Sigmoid, garis hijau tosca, menekan nilai ke rentang 0 sampai 1. Tanh, garis hitam, bentuknya mirip tetapi rentangnya minus 1 sampai 1 dan berpusat di nol.

Kelemahan keduanya terlihat di ujung kiri dan kanan: kurvanya mendatar, sehingga gradiennya hampir nol. Pada jaringan yang dalam, gradien kecil ini makin mengecil saat dibawa mundur lewat backpropagation, dan layer-layer awal hampir tidak belajar. Masalah ini disebut vanishing gradient.

ReLU, garis oranye, jauh lebih sederhana. Kalau input negatif hasilnya nol, kalau positif hasilnya sama dengan input. Gradien di sisi positif selalu satu, jadi tidak mengecil, dan komputasinya murah. Karena itu ReLU menjadi pilihan default untuk hidden layer. Garis abu-abu adalah Leaky ReLU. Di sisi positif ia sama dengan ReLU sehingga tertutup garis oranye, tetapi di sisi negatif nilainya tidak nol, melainkan miring sedikit ke bawah.

## Slide 10: Rumus dan kapan dipakai
*Perkiraan 1,2 menit*

Tabel ini merangkum rumus, rentang output, dan kapan masing-masing fungsi dipakai.

Sigmoid, satu dibagi satu ditambah e pangkat minus x, rentangnya 0 sampai 1. Fungsi ini cocok untuk output klasifikasi biner karena hasilnya bisa dibaca sebagai probabilitas.

Tanh rentangnya minus 1 sampai 1. Karena berpusat di nol, tanh banyak dipakai di dalam layer recurrent seperti LSTM.

ReLU, maksimum dari nol dan x, menjadi pilihan default untuk hidden layer. Kekurangannya, neuron yang selalu menerima input negatif bisa mati, outputnya nol terus dan tidak belajar lagi.

Leaky ReLU mengatasi masalah itu dengan memberi kemiringan kecil di sisi negatif, biasanya alfa sama dengan 0,01.

Terakhir Softmax, yang dipakai di output layer untuk klasifikasi banyak kelas. Softmax mengubah skor setiap kelas menjadi probabilitas yang jumlahnya satu. Sebagai ilustrasi, pada model batu-gunting-kertas outputnya bisa berupa 0,90 untuk batu, 0,07 untuk gunting, dan 0,03 untuk kertas. Kelas dengan probabilitas tertinggi menjadi prediksi.

## Slide 11: Optimizer: gradient descent
*Perkiraan 1,1 menit*

Bagian terakhir dari deep learning adalah optimizer, yaitu algoritma yang memperbarui bobot. Dasarnya adalah gradient descent.

Bayangkan loss sebagai permukaan sebuah lembah, dan kita ingin turun ke titik paling rendah. Gradien menunjukkan arah tanjakan, jadi kita melangkah ke arah sebaliknya. Rumusnya: w baru sama dengan w lama dikurangi eta dikali gradien loss terhadap w. Eta adalah learning rate, yaitu besar langkahnya.

Learning rate sangat menentukan hasil training. Grafik di bawah ini adalah ilustrasi bentuk kurva loss, bukan hasil eksperimen. Kalau learning rate terlalu kecil, langkahnya pendek-pendek, loss turun sangat lambat, dan training jadi lama. Kalau terlalu besar, langkahnya melompati titik terendah, sehingga loss naik turun atau bahkan terus naik. Learning rate yang pas membuat loss turun cepat lalu stabil.

Nilai yang sering dipakai sebagai titik awal adalah 0,001 atau 0,01, lalu disesuaikan dengan melihat kurva loss selama training.

## Slide 12: Variasi optimizer
*Perkiraan 1,4 menit*

Dari gradient descent dasar, muncul beberapa variasi. Baris atas membedakan berapa banyak data yang dipakai untuk satu kali update.

Batch gradient descent menghitung gradien dari seluruh data sekaligus. Hasilnya stabil, tetapi berat untuk data besar. Stochastic gradient descent atau SGD memperbarui bobot setiap satu sampel. Cepat, tetapi langkahnya berisik. Di praktik yang paling umum adalah mini-batch, misalnya 32 sampel per update, yang menjadi kompromi di antara keduanya.

Baris bawah membedakan cara langkahnya dihitung. Momentum menambahkan ingatan arah dari langkah-langkah sebelumnya, seperti bola yang menggelinding. Hasilnya lebih cepat di lereng yang konsisten dan tidak mudah terjebak goyangan.

AdaGrad dan RMSProp membuat learning rate adaptif untuk setiap parameter. Parameter yang gradiennya sering besar diberi langkah lebih kecil, dan sebaliknya. RMSProp memakai rata-rata bergerak dari kuadrat gradien, sehingga learning rate tidak terus mengecil seperti pada AdaGrad.

Adam menggabungkan momentum dan RMSProp. Karena stabil dan tidak banyak perlu disetel, Adam sering dipakai sebagai pilihan pertama. Nilai default-nya learning rate 0,001, beta satu 0,9, dan beta dua 0,999. Di tugas minggu 9 saya juga memakai Adam dengan learning rate 0,001.

## Slide 13: Bagian 2: Cara kerja dan prinsip kerja CNN
*Perkiraan 5 detik*

Masuk ke bagian kedua, yaitu Convolutional Neural Network atau CNN.

## Slide 14: Kenapa citra butuh CNN
*Perkiraan 1,3 menit*

Pertanyaan pertama: kenapa citra tidak langsung dimasukkan ke jaringan dense biasa?

Ambil contoh gambar di tugas minggu 9. Ukurannya 150 kali 100 piksel dengan 3 kanal warna, berarti ada 45.000 nilai input. Kalau langsung dihubungkan ke dense layer berisi 128 neuron, layer pertama saja sudah punya 5.760.000 bobot. Selain berat, dense layer juga tidak tahu bahwa piksel yang bersebelahan saling berhubungan, karena gambar diratakan menjadi satu baris panjang.

CNN menyelesaikan masalah ini dengan tiga prinsip.

Pertama, local connectivity. Setiap neuron hanya melihat area kecil, misalnya 3 kali 3 piksel, bukan seluruh gambar.

Kedua, weight sharing. Kernel yang sama dipakai di semua posisi gambar. Jadi pola tepi yang dipelajari di kiri atas juga bisa dikenali di kanan bawah, tanpa bobot tambahan.

Ketiga, hierarki fitur. Layer awal menangkap pola sederhana seperti tepi, lalu layer berikutnya menggabungkannya menjadi pola yang lebih kompleks.

Hasilnya, seluruh CNN di tugas minggu 9 hanya punya 94.083 parameter. Jauh lebih kecil dari satu dense layer tadi, dan akurasinya tetap tinggi.

## Slide 15: Operasi konvolusi
*Perkiraan 1,8 menit*

Operasi utama CNN adalah konvolusi. Di slide ini ada input berukuran 5 kali 5. Bagian kiri bernilai 10, artinya terang, dan bagian kanan bernilai 0, artinya gelap. Kernelnya berukuran 3 kali 3: kolom kiri bernilai 1, kolom tengah 0, dan kolom kanan minus 1. Kernel ini adalah detektor tepi vertikal.

Caranya, kernel diletakkan di pojok kiri atas input. Setiap pasangan nilai yang bertumpuk dikalikan, lalu semuanya dijumlahkan. Hasilnya menjadi satu angka di feature map. Kernel kemudian digeser satu langkah ke kanan dan dihitung lagi, begitu seterusnya sampai seluruh input tercakup.

Lihat kotak oranye: kernel berada di kolom 2 sampai 4. Setiap baris menyumbang 10 kali 1, ditambah 10 kali 0, ditambah 0 kali minus 1, yaitu 10. Tiga baris jadi 30. Sementara di posisi paling kiri semua nilainya 10, sehingga 10 dikurangi 10 hasilnya 0. Jadi feature map bernilai besar tepat di batas antara terang dan gelap. Itulah tepi yang terdeteksi.

Ukuran output dihitung dengan rumus O sama dengan N dikurangi K ditambah 2P, dibagi S, lalu ditambah 1. N adalah ukuran input, K ukuran kernel, P padding, dan S stride. Di contoh ini 5 dikurangi 3, ditambah 0, dibagi 1, ditambah 1, hasilnya 3.

Satu hal penting: di contoh ini nilai kernel saya isi sendiri. Di CNN, nilai kernel tidak diisi manual, tetapi dipelajari lewat backpropagation, sama seperti bobot pada neuron biasa.

## Slide 16: ReLU dan pooling
*Perkiraan 1,2 menit*

Setelah konvolusi, feature map dilewatkan ke ReLU. Nilai negatif diubah menjadi nol dan nilai positif dibiarkan. Contohnya, baris minus 3, 5, minus 1, 2 menjadi 0, 5, 0, 2.

Lalu pooling. Yang paling umum adalah max pooling 2 kali 2 dengan stride 2. Feature map dibagi menjadi kotak-kotak 2 kali 2, dan dari setiap kotak diambil nilai terbesarnya. Di contoh ini, input 4 kali 4 menjadi 2 kali 2. Kotak kiri atas berisi 1, 3, 5, dan 6, maksimumnya 6. Kotak kanan atas maksimumnya 4, kiri bawah 7, dan kanan bawah 9.

Pooling punya dua manfaat. Pertama, ukuran data turun menjadi seperempat, sehingga komputasi di layer berikutnya lebih ringan. Kedua, model jadi lebih tahan terhadap pergeseran kecil, karena posisi persis sebuah fitur di dalam kotak tidak lagi penting, yang penting fitur itu ada.

Pooling tidak punya parameter yang dipelajari. Selain max pooling, ada juga average pooling yang mengambil nilai rata-rata dari setiap kotak.

## Slide 17: Alur CNN dari gambar sampai kelas
*Perkiraan 1,2 menit*

Kalau digabung, alur CNN seperti ini. Gambar masuk sebagai tensor, misalnya dengan 3 kanal warna. Lalu gambar melewati beberapa blok feature extraction, dan masing-masing blok berisi konvolusi, ReLU, dan pooling. Setiap kali melewati satu blok, ukuran spasialnya mengecil, tetapi jumlah kanal atau feature map-nya bertambah. Jadi gambar berubah dari banyak piksel menjadi banyak fitur.

Di sinilah hierarki fitur terjadi. Blok pertama biasanya menangkap tepi dan perubahan warna. Blok tengah menggabungkan tepi menjadi tekstur dan bentuk sederhana, misalnya lengkungan jari. Blok akhir menangkap bagian objek yang lebih utuh.

Setelah itu feature map diratakan dengan flatten atau global average pooling menjadi satu vektor. Vektor ini masuk ke dense layer yang berperan sebagai classifier. Di ujungnya, Softmax mengubah skor menjadi probabilitas setiap kelas, dan kelas dengan probabilitas tertinggi menjadi prediksi.

Saat training, semua kernel dan bobot dense dilatih bersama lewat siklus yang sudah kita bahas di bagian pertama: forward pass, loss, backpropagation, dan update bobot.

## Slide 18: Contoh nyata: CNN tugas minggu 9
*Perkiraan 1,6 menit*

Sekarang contoh nyatanya. Di tugas minggu 9 saya membuat CNN untuk dataset Rock-Paper-Scissors dari Kaggle, yang berisi 2.188 foto gestur tangan dengan tiga kelas: batu, gunting, dan kertas.

Input-nya adalah gambar 3 kanal berukuran 100 kali 150 piksel. Ada tiga blok konvolusi. Setiap blok berisi konvolusi 3 kali 3, batch normalization, ReLU, dan max pooling 2 kali 2. Jumlah filternya 32, lalu 64, lalu 128.

Perhatikan ukurannya. Dari 100 kali 150 menjadi 50 kali 75, lalu 25 kali 37, lalu 12 kali 18, sementara jumlah kanalnya naik dari 3 menjadi 128. Ini persis pola yang kita bahas di slide sebelumnya.

Setelah itu global average pooling meringkas 128 feature map menjadi vektor berisi 128 nilai, lalu ada dropout 0,3 dan dense layer dengan 3 output. Total parameternya 94.083.

Model dilatih selama 25 epoch dengan optimizer Adam, learning rate 0,001, dan loss Cross-Entropy. Pada 329 gambar test yang tidak pernah dilihat saat training, akurasinya 99,09 persen, dengan F1-score rata-rata 0,991. Hanya 3 gambar yang salah diprediksi.

Satu catatan: semua foto di dataset ini berlatar hijau dengan pencahayaan yang mirip. Jadi angka setinggi ini belum tentu sama kalau model diuji pada foto tangan dengan latar belakang lain.

## Slide 19: Ringkasan
*Perkiraan 53 detik*

Sebagai ringkasan.

Deep learning belajar dengan mengulang empat langkah: forward pass, menghitung loss, backpropagation, dan update bobot oleh optimizer. Layer menentukan bagaimana data diolah. Activation function memberi non-linearitas, dengan ReLU untuk hidden layer dan Softmax untuk output klasifikasi. Optimizer seperti Adam menentukan bagaimana bobot bergerak menuju loss yang kecil.

CNN memakai prinsip local connectivity, weight sharing, dan hierarki fitur. Konvolusi mendeteksi pola, ReLU membuang nilai negatif, pooling memperkecil ukuran, lalu dense layer dan Softmax melakukan klasifikasi. Prinsip ini membuat CNN efisien untuk citra, seperti terlihat di model minggu 9 yang hanya punya sekitar 94 ribu parameter tetapi mencapai akurasi test 99,09 persen.

Sekian presentasi dari saya, Faizal Deshta Nugraha. Terima kasih.

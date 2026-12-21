# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding
Jaya Jaya Institut merupakan institusi pendidikan yang menghadapi tantangan dalam mempertahankan keberlangsungan studi mahasiswa. Salah satu permasalahan yang perlu mendapatkan perhatian adalah tingginya jumlah mahasiswa yang mengalami dropout atau berhenti sebelum menyelesaikan pendidikannya.

Kondisi tersebut berdampak terhadap performa institusi, tingkat keberhasilan pendidikan, serta efektivitas pengelolaan mahasiswa. Oleh karena itu, diperlukan analisis data untuk memahami faktor-faktor yang berkaitan dengan status keberhasilan mahasiswa dan membangun sistem yang dapat membantu pihak institusi dalam mengidentifikasi potensi permasalahan akademik mahasiswa.

Melalui pendekatan data science dan machine learning, proyek ini bertujuan menghasilkan insight berbasis data serta prototype sistem prediksi status mahasiswa yang dapat mendukung proses pengambilan keputusan.

### Permasalahan Bisnis
Terdapat beberapa permasalahan yang menjadi fokus dalam proyek ini sebagai berikut:

1. Institusi perlu memahami distribusi status mahasiswa, yaitu Graduate, Dropout, dan Enrolled
2. Belum optimalnya pemanfaatan data akademik dan demografis mahasiswa untuk mengidentifikasi faktor-faktor yang berkaitan dengan dropout
3. Diperlukan sistem monitoring yang dapat membantu pihak institusi memantau performa mahasiswa melalui dashboard interaktif
4. Diperlukan solusi machine learning untuk memprediksi status mahasiswa berdasarkan karakteristik akademik, demografis, dan informasi pendukung lainnya

### Cakupan Proyek
Terdapat beberapa cakupan proyek sebagai berikut:

1. Business Understanding: Mengidentifikasi permasalahan bisnis dan menentukan tujuan analisis
2. Data Understanding: Memahami struktur dataset, tipe data, distribusi variabel, dan karakteristik data
3. Data Preparation: Melakukan pemeriksaan missing values, duplikasi, serta menyiapkan data untuk proses pemodelan
4. Exploratory Data Analysis (EDA): Menganalisis hubungan antara karakteristik mahasiswa dengan status akhirnya
5. Modeling: Membangun dan membandingkan beberapa algoritma klasifikasi, yaitu K-Nearest Neighbors (KNN), Decision Tree, Random Forest (RF), Support Vector Machine (SVM), dan Naive Bayes.
6. Evaluation: Mengevaluasi performa model menggunakan accuracy, precision, recall, dan F1-score.
7. Deployment: Mengembangkan prototype sistem prediksi menggunakan Streamlit serta business dashboard menggunakan Metabase.

### Persiapan

Sumber data: https://raw.githubusercontent.com/dicodingacademy/dicoding_dataset/main/students_performance/data.csv

**Setup environment:**
Untuk menginstal seluruh dependencies, jalankan perintah:

```bash
pip install -r requirements.txt
```

#### 1. Setup Environment

Proyek ini menggunakan Python 3.12.5.

**Setup Environment - Shell/Terminal**

1. Clone repository:

```bash
git clone <URL_REPOSITORY>
cd <NAMA_FOLDER_PROYEK>
```

2. Buat virtual environment:

```bash
python -m venv venv
```

3. Aktifkan virtual environment:

```bash
venv\Scripts\activate
```

4. Instal seluruh library yang dibutuhkan:

```bash
pip install -r requirements.txt
```

#### 2. Menjalankan Dashboard Metabase

Dashboard dikembangkan menggunakan Metabase versi `v0.46.4` dan dijalankan melalui Docker. Data mahasiswa disimpan pada database Supabase yang terhubung dengan Metabase.

**Langkah-langkah menjalankan Metabase:**

1. Pastikan Docker Desktop sudah terinstal dan berjalan.
2. Pastikan file `metabase.db.mv.db` tersedia di folder proyek.
3. Buat container Metabase menggunakan image versi `v0.46.4`:

```bash
docker run -d -p 3000:3000 --name metabase metabase/metabase:v0.46.4
```

4. Salin file database Metabase ke dalam container:

```bash
docker cp metabase.db.mv.db metabase:/metabase.db/metabase.db.mv.db
```

5. Restart container Metabase:

```bash
docker restart metabase
```

6. Tunggu hingga Metabase selesai melakukan proses startup.
7. Buka browser dan akses:

```text
http://localhost:3000
```

8. Login menggunakan akun Metabase yang telah dikonfigurasi. Dashboard dapat diakses melalui menu **Our Analytics** (nama dashboard Jaya Jaya Institut).

#### 3. Menjalankan Aplikasi Machine Learning

Aplikasi prediksi status mahasiswa dikembangkan menggunakan Streamlit. Untuk menjalankan aplikasi, aktifkan virtual environment dan jalankan perintah berikut:

```bash
streamlit run app.py
```


## Business Dashboard
Business dashboard dikembangkan menggunakan Metabase untuk membantu pihak Jaya Jaya Institut memantau kondisi dan performa mahasiswa berdasarkan data yang tersedia. Terdapat beberapa informasi yang disajikan pada dashboard sebagai berikut:

1. Distribusi status mahasiswa berdasarkan kategori Dropout, Enrolled, dan Graduate.
2. Distribusi status mahasiswa berdasarkan jenis kelamin
3. Hubungan antara kondisi keuangan mahasiswa dengan status akhir, termasuk status pembayaran biaya kuliah dan kepemilikan utang.
4. Distribusi status mahasiswa berdasarkan kepemilikan beasiswa.
5. Perbandingan usia mahasiswa berdasarkan status akhir
6. Performa akademik mahasiswa berdasarkan jumlah mata kuliah yang disetujui dan nilai pada semester pertama maupun semester kedua.

Dashboard ini diharapkan dapat membantu institusi mengidentifikasi kelompok mahasiswa yang membutuhkan perhatian lebih lanjut serta mendukung pengambilan keputusan berdasarkan data.


## Menjalankan Sistem Machine Learning
Prototype sistem machine learning dikembangkan menggunakan Streamlit untuk memprediksi status mahasiswa berdasarkan karakteristik yang dimasukkan oleh pengguna. Model yang digunakan adalah **Support Vector Machine (SVM)**, yang dipilih berdasarkan hasil perbandingan performa lima algoritma klasifikasi.

Prototype menyediakan dua fitur utama:

1. Prediksi Satu Mahasiswa

   Pengguna dapat memasukkan informasi seorang mahasiswa melalui formulir yang tersedia. Sistem kemudian memproses data tersebut menggunakan model Support Vector Machine (SVM) dan menampilkan hasil prediksi status mahasiswa.

2. Prediksi Banyak Mahasiswa

   Pengguna dapat mengunggah file CSV yang berisi data beberapa mahasiswa. Sistem akan melakukan prediksi terhadap seluruh data dan menghasilkan hasil prediksi dalam bentuk tabel yang dapat diunduh.

Model yang telah dilatih disimpan dalam format .pkl dan digunakan kembali pada aplikasi Streamlit.

**Link Prototype Machine Learning**: https://jaya-jaya-institut-dtxmuqcrptzbgnniz73akp.streamlit.app/#student-status-prediction

**Cara menjalankan aplikasi secara lokal:**

- Clone repository proyek
- Install seluruh dependencies menggunakan requirements.txt
- Jalankan aplikasi melalui terminal
- streamlit run app.py
- Buka alamat lokal yang ditampilkan oleh Streamlit pada browser

## Conclusion
**Analisis Performa Akademik**

Berdasarkan dashboard yang telah dibuat, rata-rata nilai akademik menunjukkan perbedaan yang cukup signifikan antara mahasiswa Dropout, Enrolled, dan Graduate sebagai berikut:

- Mahasiswa Dropout memiliki rata-rata nilai sebesar 7,26 pada semester pertama, kemudian menurun menjadi 5,90 pada semester kedua.
- Mahasiswa Graduate memiliki rata-rata nilai yang relatif stabil, yaitu 12,64 pada semester pertama dan meningkat menjadi 12,70 pada semester kedua. 

Perbedaan ini mengindikasikan bahwa mahasiswa dengan performa akademik lebih rendah, khususnya yang mengalami penurunan nilai pada semester berikutnya, merupakan kelompok yang perlu mendapatkan perhatian terkait kondisi akademiknya

**Analisis Kondisi Finansial**

Berdasarkan dasboard yang telah dibuat terdapat perbedaan proporsi pada aspek finansial antara mahasiswa Dropout, Enrolled, dan Graduate sebagai berikut:

1. Tunggakan

- Mahasiswa yang memiliki tunggakan menunjukkan proporsi dropout yang lebih tinggi. Dari 413 mahasiswa dengan tunggakan, sebanyak 312 mahasiswa atau sekitar 75,5% berstatus Dropout.
- Pada mahasiswa tanpa tunggakan menunjukkan proporsi Dropout yang lebih rendah. Dari 3921 mahasiswa sekitar 28,3% berstatus Dropout.

2. Beasiswa

- Pada mahasiswa yang mendapatkan beasiswa menunjukkan proporsi kelulusan yang lebih tinggi yakni sekitar 86,2% dengan berstatus graduate
- Pada mahasiswa yang tidak mendapatkan beasiswa menunjukkan proporsi kelulusan yang lebih rendah yakni sekitar 38,6.

3. Ketepatan Pembayaran kuliah

- Pada mahasiswa yang tidak membayar biaya kuliah tepat waktu, proporsi Dropout mencapai 86,6%, sedangkan Graduate hanya sebesar 5,5%.
- Pada mahasiswa yang membayar biaya kuliah tepat waktu, proporsi Dropout sebesar 24,7% dan Graduate mencapai 56%.


4. Kelompok Usia
- Mahasiswa berusia 17–25 tahun memiliki proporsi Dropout sekitar 24,8%.
- Mahasiswa usia 26–30 tahun, proporsi Dropout meningkat menjadi sekitar 59,8%.
- Kelompok usia 31–35 tahun memiliki proporsi Dropout sebesar 54,4%, usia 36–40 tahun sebesar 56,3%, dan usia di atas 40 tahun sebesar 50,7%.

Hasil tersebut menunjukkan bahwa tunggakan pembayaran, ketepatan pembayaran biaya kuliah, penerimaan beasiswa, dan kelompok usia memiliki keterkaitan dengan perbedaan distribusi status mahasiswa. Mahasiswa dengan tunggakan, keterlambatan pembayaran, tidak menerima beasiswa, serta mahasiswa pada kelompok usia 26 tahun ke atas menunjukkan proporsi Dropout yang relatif lebih tinggi. Temuan ini dapat menjadi bahan pertimbangan institusi dalam menentukan prioritas pemantauan dan pendampingan mahasiswa.

### Rekomendasi Action Items

Beberapa rekomendasi yang dapat dilakukan oleh Jaya Jaya Institut adalah:

1. Meningkatkan monitoring performa akademik: Melakukan pemantauan rutin terhadap jumlah mata kuliah yang diselesaikan dan nilai mahasiswa, terutama pada semester pertama dan kedua.
2. Memberikan pendampingan akademik: Menyediakan program konsultasi atau bimbingan tambahan bagi mahasiswa yang menunjukkan penurunan performa akademik.
3. Memperhatikan kondisi finansial mahasiswa: Mengidentifikasi mahasiswa yang mengalami kendala pembayaran biaya kuliah atau memiliki tanggungan keuangan untuk diberikan informasi mengenai bantuan finansial yang tersedia.
4. Mengoptimalkan program beasiswa: Melakukan evaluasi dan sosialisasi program beasiswa agar dapat menjangkau mahasiswa yang membutuhkan dukungan finansial.
5. Memanfaatkan dashboard secara berkala: Menggunakan business dashboard sebagai sarana monitoring dan evaluasi kondisi mahasiswa.
6. Menggunakan model prediksi sebagai alat pendukung: Memanfaatkan hasil prediksi Random Forest untuk membantu proses identifikasi awal, kemudian melakukan verifikasi dan pendampingan lebih lanjut oleh pihak institusi.

## Akses Dashboard Metabase

Email: putripitamutia99@gmail.com

Password: HPsAy9CZYI?XrF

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
Proyek ini dikembangkan menggunakan Python versi 3.12.5 dengan dependencies sebagai berikut:
```
- Python 3.12.5
- Streamlit 1.41.1
- Pandas
- NumPy
- Scikit-learn 1.6.1
- Matplotlib
```
Untuk menginstal seluruh dependencies, jalankan perintah:

```bash
pip install -r requirements.txt
```

Tools yang digunakan:
- Google Colab / Visual Studio Code
- Python
- Pandas dan NumPy
- Matplotlib
- Scikit-learn
- Metabase
- Supabase
- Streamlit Community Cloud

## Business Dashboard
Business dashboard dikembangkan menggunakan Metabase untuk membantu pihak Jaya Jaya Institut memantau kondisi dan performa mahasiswa berdasarkan data yang tersedia. Terdapat beberapa informasi yang disajikan pada dashboard sebagai berikut:

1. Distribusi status mahasiswa berdasarkan kategori Dropout, Enrolled, dan Graduate.
2. Distribusi status mahasiswa berdasarkan jenis kelamin
3. Hubungan antara kondisi keuangan mahasiswa dengan status akhir, termasuk status pembayaran biaya kuliah dan kepemilikan utang.\
4. Distribusi status mahasiswa berdasarkan kepemilikan beasiswa.
5. Perbandingan usia mahasiswa berdasarkan status akhir
6. Performa akademik mahasiswa berdasarkan jumlah mata kuliah yang disetujui dan nilai pada semester pertama maupun semester kedua.

Dashboard ini diharapkan dapat membantu institusi mengidentifikasi kelompok mahasiswa yang membutuhkan perhatian lebih lanjut serta mendukung pengambilan keputusan berdasarkan data.


## Menjalankan Sistem Machine Learning
Prototype sistem machine learning dikembangkan menggunakan Streamlit untuk memprediksi status mahasiswa berdasarkan karakteristik yang dimasukkan oleh pengguna. Model yang digunakan adalah **Random Forest Classifier**, yang dipilih berdasarkan hasil perbandingan performa lima algoritma klasifikasi.

Prototype menyediakan dua fitur utama:
1. Prediksi Satu Mahasiswa
   Pengguna dapat memasukkan informasi seorang mahasiswa melalui formulir yang tersedia. Sistem kemudian memproses data tersebut menggunakan model Random Forest dan menampilkan hasil prediksi status mahasiswa.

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
Berdasarkan hasil analisis terhadap 4.424 data mahasiswa, ditemukan bahwa kategori Graduate merupakan kelompok terbesar dengan 2.209 mahasiswa (49,93%), diikuti Dropout sebanyak 1.421 mahasiswa (32,12%) dan Enrolled sebanyak 794 mahasiswa (17,95%).

Hasil Exploratory Data Analysis menunjukkan adanya beberapa karakteristik yang berkaitan dengan status mahasiswa yaitu faktor akademik, khususnya jumlah mata kuliah yang berhasil diselesaikan dan nilai akademik pada semester pertama maupun kedua, menunjukkan hubungan yang kuat dengan status akhir mahasiswa.

Selain itu, kondisi pembayaran biaya kuliah, kepemilikan utang, dan beasiswa juga memperlihatkan perbedaan distribusi status mahasiswa. Temuan tersebut bersifat deskriptif dan tidak dapat langsung diartikan sebagai hubungan sebab-akibat.

Pada tahap pemodelan, dilakukan perbandingan lima algoritma klasifikasi. Random Forest memperoleh performa terbaik dengan accuracy sekitar **77,51%** berdasarkan hasil evaluasi model yang digunakan.

Model tersebut kemudian digunakan ke dalam prototype Streamlit agar pengguna dapat melakukan prediksi status mahasiswa secara individual maupun dalam jumlah banyak. Sementara itu, dashboard Metabase menyediakan visualisasi untuk membantu pemantauan kondisi mahasiswa.

Secara keseluruhan, proyek ini menghasilkan solusi berbasis data yang dapat mendukung proses monitoring dan identifikasi mahasiswa yang berpotensi mengalami permasalahan akademik.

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

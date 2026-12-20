# Jaya Jaya Institut — Streamlit Prototype

## Isi folder
- `app.py`: aplikasi prediksi status mahasiswa.
- `model/random_forest_model.pkl`: model Random Forest dari notebook.
- `requirements.txt`: dependensi aplikasi.

## Menjalankan di komputer lokal
1. Pastikan Python 3.10–3.12 sudah terpasang.
2. Buka terminal pada folder proyek.
3. Buat virtual environment (opsional tetapi disarankan):
   - Windows: `py -m venv .venv`
   - Windows: `.venv\\Scripts\\activate`
4. Instal dependensi:
   `pip install -r requirements.txt`
5. Jalankan:
   `streamlit run app.py`

Aplikasi mengambil dataset referensi dari URL publik GitHub Dicoding untuk mengisi pilihan kategori dan nilai awal pada form. Pastikan koneksi internet aktif.

## Deploy ke Streamlit Community Cloud
1. Buat repository GitHub baru.
2. Upload `app.py`, `requirements.txt`, dan folder `model/` beserta file `.pkl`.
3. Buka https://share.streamlit.io/ dan login dengan GitHub.
4. Pilih **Create app**, pilih repository, branch, dan `app.py`.
5. Deploy. Setelah selesai, salin URL aplikasi ke dokumen proyek.

## Catatan model
Model dilatih menggunakan 36 fitur mentah (tanpa StandardScaler) dan target:
- 0 = Dropout
- 1 = Enrolled
- 2 = Graduate

Model pickle dibuat dengan scikit-learn 1.6.1; karena itu versi tersebut dipin pada `requirements.txt`.
Model menggunakan fitur semester 1 dan semester 2, sehingga prototipe ini lebih sesuai digunakan setelah data semester 2 tersedia.

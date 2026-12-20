import streamlit as st
import pandas as pd
import numpy as np
import pickle
import matplotlib.pyplot as plt
from pathlib import Path

# =========================================================
# KONFIGURASI
# =========================================================
st.set_page_config(
    page_title="Jaya Jaya Institut | Student Risk Prediction",
    page_icon="🎓",
    layout="wide"
)

MODEL_PATH = Path(__file__).parent / "model" / "random_forest_model.pkl"
DATA_URL = (
    "https://raw.githubusercontent.com/dicodingacademy/"
    "dicoding_dataset/main/students_performance/data.csv"
)

FEATURES = [
    "Marital_status", "Application_mode", "Application_order", "Course",
    "Daytime_evening_attendance", "Previous_qualification",
    "Previous_qualification_grade", "Nacionality", "Mothers_qualification",
    "Fathers_qualification", "Mothers_occupation", "Fathers_occupation",
    "Admission_grade", "Displaced", "Educational_special_needs", "Debtor",
    "Tuition_fees_up_to_date", "Gender", "Scholarship_holder",
    "Age_at_enrollment", "International",
    "Curricular_units_1st_sem_credited",
    "Curricular_units_1st_sem_enrolled",
    "Curricular_units_1st_sem_evaluations",
    "Curricular_units_1st_sem_approved",
    "Curricular_units_1st_sem_grade",
    "Curricular_units_1st_sem_without_evaluations",
    "Curricular_units_2nd_sem_credited",
    "Curricular_units_2nd_sem_enrolled",
    "Curricular_units_2nd_sem_evaluations",
    "Curricular_units_2nd_sem_approved",
    "Curricular_units_2nd_sem_grade",
    "Curricular_units_2nd_sem_without_evaluations",
    "Unemployment_rate", "Inflation_rate", "GDP"
]

STATUS_NAMES = {0: "Dropout", 1: "Enrolled", 2: "Graduate"}
STATUS_COLORS = {
    "Dropout": "#F2E39B",
    "Enrolled": "#A8C6E7",
    "Graduate": "#4F80C9"
}

# =========================================================
# LOAD MODEL & REFERENCE DATA
# =========================================================
@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as file:
        return pickle.load(file)

@st.cache_data(ttl=3600)
def load_reference_data():
    data = pd.read_csv(DATA_URL, sep=";")
    return data

try:
    model = load_model()
    reference_df = load_reference_data()
except Exception as exc:
    st.error("Model atau data referensi gagal dimuat.")
    st.exception(exc)
    st.stop()

missing_model_features = [
    col for col in FEATURES
    if col not in list(getattr(model, "feature_names_in_", FEATURES))
]
if missing_model_features:
    st.error(f"Fitur model tidak sesuai: {missing_model_features}")
    st.stop()

# =========================================================
# STYLE
# =========================================================
st.markdown("""
<style>
    .stApp { background: #FFFDF6; }
    .main-title {
        background: #FFF7D6;
        border: 1px solid #F2E39B;
        padding: 1.25rem 1.5rem;
        border-radius: 14px;
        margin-bottom: 1rem;
    }
    .main-title h1 { color: #263B5A; margin-bottom: .25rem; }
    .main-title p { color: #52647D; margin-bottom: 0; }
    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #E8EDF4;
        padding: 14px;
        border-radius: 12px;
    }
    .note {
        background: #EEF4FB;
        border-left: 4px solid #7FA8D6;
        padding: 12px 15px;
        border-radius: 8px;
        color: #34445B;
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================
st.markdown("""
<div class="main-title">
    <h1>Student Status Prediction</h1>
    <p><b>Jaya Jaya Institut</b> · Student Performance & Retention</p>
    <p>Prototype untuk memperkirakan status mahasiswa berdasarkan data demografi,
    pendaftaran, administrasi, dan performa akademik.</p>
</div>
""", unsafe_allow_html=True)

total_students = len(reference_df)
dropout_total = int((reference_df["Status"] == "Dropout").sum())
graduate_total = int((reference_df["Status"] == "Graduate").sum())
enrolled_total = int((reference_df["Status"] == "Enrolled").sum())

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Data Referensi", f"{total_students:,}")
m2.metric("Dropout", f"{dropout_total:,}")
m3.metric("Enrolled", f"{enrolled_total:,}")
m4.metric("Graduate", f"{graduate_total:,}")

st.markdown(
    '<div class="note">Catatan: model menggunakan 36 fitur, termasuk informasi semester 1 dan 2. '
    'Karena itu, prediksi ini lebih sesuai dilakukan setelah data semester 2 tersedia, '
    'bukan sebagai sistem peringatan dini sejak awal pendaftaran.</div>',
    unsafe_allow_html=True
)

# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.title("Navigasi")
page = st.sidebar.radio(
    "Pilih halaman",
    ["Prediksi satu mahasiswa", "Prediksi banyak mahasiswa", "Tentang model"]
)
st.sidebar.caption("Jaya Jaya Institut · Data Science Project")

# =========================================================
# HELPER
# =========================================================
def human_label(column):
    labels = {
        "Marital_status": "Status Pernikahan",
        "Application_mode": "Jalur Pendaftaran",
        "Application_order": "Urutan Pilihan Program Studi",
        "Course": "Program Studi (kode)",
        "Daytime_evening_attendance": "Waktu Perkuliahan (1=Siang, 0=Sore)",
        "Previous_qualification": "Pendidikan Sebelumnya (kode)",
        "Previous_qualification_grade": "Nilai Pendidikan Sebelumnya",
        "Nacionality": "Kewarganegaraan (kode)",
        "Mothers_qualification": "Pendidikan Ibu (kode)",
        "Fathers_qualification": "Pendidikan Ayah (kode)",
        "Mothers_occupation": "Pekerjaan Ibu (kode)",
        "Fathers_occupation": "Pekerjaan Ayah (kode)",
        "Admission_grade": "Nilai Penerimaan",
        "Displaced": "Mahasiswa Pindahan (1=Ya)",
        "Educational_special_needs": "Kebutuhan Pendidikan Khusus (1=Ya)",
        "Debtor": "Memiliki Tunggakan (1=Ya)",
        "Tuition_fees_up_to_date": "Pembayaran UKT Tepat Waktu (1=Ya)",
        "Gender": "Jenis Kelamin (1=Laki-laki, 0=Perempuan)",
        "Scholarship_holder": "Penerima Beasiswa (1=Ya)",
        "Age_at_enrollment": "Usia Saat Pendaftaran",
        "International": "Mahasiswa Internasional (1=Ya)",
        "Unemployment_rate": "Tingkat Pengangguran",
        "Inflation_rate": "Tingkat Inflasi",
        "GDP": "GDP"
    }
    if column in labels:
        return labels[column]
    name = column.replace("Curricular_units_", "Unit ").replace("_1st_sem", " Semester 1")
    name = name.replace("_2nd_sem", " Semester 2")
    name = name.replace("_", " ").title()
    name = name.replace("Without Evaluations", "Tanpa Evaluasi")
    name = name.replace("Credited", "SKS Diakui")
    name = name.replace("Enrolled", "Mata Kuliah Diambil")
    name = name.replace("Evaluations", "Evaluasi")
    name = name.replace("Approved", "Mata Kuliah Lulus")
    name = name.replace("Grade", "Rata-rata Nilai")
    return name

def build_input_form():
    values = {}
    groups = {
        "Demografi": [
            "Marital_status", "Gender", "Age_at_enrollment",
            "Nacionality", "International", "Displaced",
            "Educational_special_needs"
        ],
        "Pendaftaran & pendidikan sebelumnya": [
            "Application_mode", "Application_order", "Course",
            "Previous_qualification", "Previous_qualification_grade",
            "Admission_grade", "Daytime_evening_attendance",
            "Mothers_qualification", "Fathers_qualification",
            "Mothers_occupation", "Fathers_occupation"
        ],
        "Administrasi & keuangan": [
            "Debtor", "Tuition_fees_up_to_date", "Scholarship_holder"
        ],
        "Akademik semester 1": [
            "Curricular_units_1st_sem_credited",
            "Curricular_units_1st_sem_enrolled",
            "Curricular_units_1st_sem_evaluations",
            "Curricular_units_1st_sem_approved",
            "Curricular_units_1st_sem_grade",
            "Curricular_units_1st_sem_without_evaluations"
        ],
        "Akademik semester 2": [
            "Curricular_units_2nd_sem_credited",
            "Curricular_units_2nd_sem_enrolled",
            "Curricular_units_2nd_sem_evaluations",
            "Curricular_units_2nd_sem_approved",
            "Curricular_units_2nd_sem_grade",
            "Curricular_units_2nd_sem_without_evaluations"
        ],
        "Kondisi ekonomi": [
            "Unemployment_rate", "Inflation_rate", "GDP"
        ]
    }

    for group_name, columns in groups.items():
        with st.expander(group_name, expanded=(group_name == "Demografi")):
            cols = st.columns(2)
            for idx, col_name in enumerate(columns):
                series = pd.to_numeric(reference_df[col_name], errors="coerce").dropna()
                unique_values = sorted(series.unique().tolist())
                default = float(series.median()) if len(series) else 0
                with cols[idx % 2]:
                    label = human_label(col_name)
                    if len(unique_values) <= 20:
                        options = unique_values
                        default_value = min(options, key=lambda x: abs(x - default))
                        selected = st.selectbox(
                            label,
                            options=options,
                            index=options.index(default_value),
                            format_func=lambda x: str(int(x)) if float(x).is_integer() else str(x),
                            key=f"single_{col_name}"
                        )
                        values[col_name] = selected
                    else:
                        min_value = float(series.min())
                        max_value = float(series.max())
                        step = 0.1 if col_name in [
                            "Unemployment_rate", "Inflation_rate", "GDP",
                            "Curricular_units_1st_sem_grade",
                            "Curricular_units_2nd_sem_grade"
                        ] else 1.0
                        selected = st.number_input(
                            label,
                            min_value=min_value,
                            max_value=max_value,
                            value=float(np.clip(default, min_value, max_value)),
                            step=step,
                            key=f"single_{col_name}"
                        )
                        values[col_name] = selected
    return values

def show_prediction(input_df):
    prediction = int(model.predict(input_df[FEATURES])[0])
    probabilities = model.predict_proba(input_df[FEATURES])[0]
    status = STATUS_NAMES[prediction]

    st.subheader("Hasil Prediksi")
    color = STATUS_COLORS[status]
    st.markdown(
        f'<div style="background:{color};padding:18px;border-radius:12px;'
        f'color:#24344D;font-size:25px;font-weight:700;">Prediksi Status: {status}</div>',
        unsafe_allow_html=True
    )
    st.write("Probabilitas prediksi untuk setiap status:")
    probability_df = pd.DataFrame({
        "Status": [STATUS_NAMES[int(c)] for c in model.classes_],
        "Probabilitas": probabilities
    }).sort_values("Probabilitas", ascending=False)
    st.bar_chart(probability_df.set_index("Status"))
    st.dataframe(
        probability_df.assign(
            **{"Probabilitas (%)": (probability_df["Probabilitas"] * 100).round(2)}
        )[["Status", "Probabilitas (%)"]],
        hide_index=True,
        use_container_width=True
    )
    st.caption(
        "Hasil merupakan estimasi model, bukan keputusan final. "
        "Gunakan sebagai bahan peninjauan dan dukungan, bukan satu-satunya dasar keputusan."
    )

# =========================================================
# PAGE: SINGLE PREDICTION
# =========================================================
if page == "Prediksi satu mahasiswa":
    st.subheader("Prediksi Status Satu Mahasiswa")
    st.write("Isi data mahasiswa pada setiap bagian. Nilai awal diisi menggunakan median atau kategori yang umum pada dataset.")
    with st.form("student_form"):
        student_values = build_input_form()
        submitted = st.form_submit_button("Prediksi Status Mahasiswa", type="primary", use_container_width=True)
    if submitted:
        student_df = pd.DataFrame([student_values], columns=FEATURES)
        show_prediction(student_df)

# =========================================================
# PAGE: BATCH PREDICTION
# =========================================================
elif page == "Prediksi banyak mahasiswa":
    st.subheader("Prediksi Banyak Mahasiswa melalui CSV")
    st.write("Unggah file CSV yang memiliki 36 kolom fitur sesuai nama kolom dataset. Kolom `Status` tidak perlu disertakan.")
    st.download_button(
        "Unduh template CSV",
        data=pd.DataFrame(columns=FEATURES).to_csv(index=False).encode("utf-8"),
        file_name="template_input_mahasiswa.csv",
        mime="text/csv"
    )
    uploaded = st.file_uploader("Pilih file CSV", type=["csv"])
    if uploaded is not None:
        batch_df = pd.read_csv(uploaded)
        missing = [c for c in FEATURES if c not in batch_df.columns]
        if missing:
            st.error("Kolom berikut belum tersedia: " + ", ".join(missing))
        else:
            batch_features = batch_df[FEATURES].copy()
            if batch_features.isnull().any().any():
                st.error("Masih ada nilai kosong pada kolom fitur. Lengkapi terlebih dahulu.")
            else:
                predictions = model.predict(batch_features)
                probabilities = model.predict_proba(batch_features)
                results = batch_df.copy()
                results["Predicted_Status"] = [STATUS_NAMES[int(x)] for x in predictions]
                for idx, class_id in enumerate(model.classes_):
                    class_name = STATUS_NAMES[int(class_id)]
                    results[f"Probability_{class_name}"] = probabilities[:, idx]
                st.success(f"Prediksi selesai untuk {len(results):,} mahasiswa.")
                st.dataframe(results.head(100), use_container_width=True)
                st.download_button(
                    "Unduh hasil prediksi",
                    data=results.to_csv(index=False).encode("utf-8-sig"),
                    file_name="hasil_prediksi_mahasiswa.csv",
                    mime="text/csv"
                )
                st.subheader("Ringkasan hasil prediksi")
                st.bar_chart(results["Predicted_Status"].value_counts())

# =========================================================
# PAGE: ABOUT
# =========================================================
else:
    st.subheader("Tentang Model")
    st.markdown("""
    **Algoritma:** Random Forest Classifier

    **Target klasifikasi:**
    - `0` = Dropout
    - `1` = Enrolled
    - `2` = Graduate

    **Jumlah fitur:** 36

    **Data:** Student Performance Dataset dari Dicoding.

    Model dipilih setelah dibandingkan dengan KNN, Decision Tree, SVM, dan Naive Bayes.
    Pada evaluasi notebook, Random Forest memperoleh accuracy sekitar **77,51%**
    dan macro F1-score sekitar **69,96%**.

    **Batasan penggunaan:** model menggunakan fitur akademik semester 1 dan semester 2.
    Oleh sebab itu, hasilnya tidak boleh diposisikan sebagai prediksi dini sebelum
    informasi semester 2 tersedia. Performa kelas `Enrolled` juga masih lebih rendah
    dibandingkan kelas lainnya.
    """)
    st.markdown("#### Fitur yang digunakan")
    st.dataframe(pd.DataFrame({"Nama fitur": FEATURES}), use_container_width=True, hide_index=True)

    if hasattr(model, "feature_importances_"):
        importance = pd.DataFrame({
            "Fitur": FEATURES,
            "Importance": model.feature_importances_
        }).sort_values("Importance", ascending=False).head(12)
        st.markdown("#### 12 fitur dengan tingkat kepentingan tertinggi")
        st.bar_chart(importance.set_index("Fitur"))

st.divider()
st.caption("Jaya Jaya Institut · Student Status Prediction Prototype | Dibuat untuk proyek akhir Data Science")

# Decision Support System (DSS) Application

Aplikasi Sistem Pendukung Keputusan (DSS) profesional berbasis web yang dibangun menggunakan **Streamlit**. Aplikasi ini dirancang untuk membantu pengambil keputusan dalam menganalisis data, mengevaluasi alternatif, dan memilih strategi terbaik menggunakan berbagai metode kuantitatif.

## 🚀 Fitur Utama

1. **Data Driven DSS**: Upload dan analisis eksplorasi dataset (CSV/Excel) secara otomatis.
2. **Payoff Table**: Input dinamis matriks keputusan (Alternatif vs State of Nature).
3. **EV & EOL**: Perhitungan Expected Value dan Expected Opportunity Loss dengan validasi probabilitas.
4. **Uncertainty**: Analisis keputusan tanpa probabilitas (Maximax, Maximin, Minimax Regret, Laplace).
5. **Distribusi**: Analisis statistik deskriptif dan visualisasi distribusi probabilitas data.
6. **Fungsi Utilitas**: Pemodelan preferensi risiko (Risk Averse, Neutral, Seeking).
7. **Monte Carlo Simulation**: Simulasi probabilistik untuk mengestimasi rentang hasil yang mungkin.
8. **Rekomendasi Otomatis**: Sistem scoring yang mengagregasi semua hasil analisis untuk memberikan rekomendasi akhir yang terukur.

## 🛠️ Teknologi

- **Python 3.11+**
- **Streamlit** (Framework UI)
- **Pandas & NumPy** (Manipulasi Data & Komputasi)
- **Plotly** (Visualisasi Interaktif)
- **SciPy** (Statistik Lanjutan)
- **OpenPyXL** (Dukungan file Excel)

## 📂 Struktur Project

```text
DSS_Streamlit/
│
├── app.py                  # Entry point aplikasi
├── modules/                # Logika dan UI per fitur
│   ├── home.py
│   ├── data_driven.py
│   ├── payoff.py
│   ├── ev_eol.py
│   ├── uncertainty.py
│   ├── distribution.py
│   ├── utility.py
│   ├── montecarlo.py
│   └── recommendation.py
├── assets/
│   └── style.css           # Custom CSS untuk tema modern
├── utils/
│   ├── calculations.py     # Fungsi matematika inti
│   └── helpers.py          # Helper UI dan inisialisasi
├── requirements.txt        # Dependensi Python
└── README.md
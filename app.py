
import streamlit as st
import pandas as pd
from io import StringIO

st.set_page_config(page_title="Generator Kartu Ujian", layout="wide")

st.markdown('''
    <style>
    @media print { .no-print { display: none !important; } }
    .card-container {
        border: 2px solid #000;
        padding: 15px;
        margin-bottom: 20px;
        background-color: white;
        display: flex;
        color: black;
        border-radius: 10px;
    }
    .photo-box { width: 120px; height: 150px; border: 1px solid #ccc; margin-right: 20px; overflow: hidden; }
    .photo-box img { width: 100%; height: 100%; object-fit: cover; }
    .info-box { flex: 1; }
    </style>
''', unsafe_allow_html=True)

st.title("📇 Digital Card Generator")
data_input = st.text_area("Paste Data Excel di Sini", height=150)

if data_input:
    try:
        df = pd.read_csv(StringIO(data_input), sep='\t', header=None, 
                         names=['Nama', 'NISN', 'TTL', 'Kelas', 'Foto'])
        
        if st.button("Generate Preview"):
            grid_cols = st.columns(2)
            for index, row in df.iterrows():
                with grid_cols[index % 2]:
                    # GANTI 'USERNAME' dan 'REPO' dengan milikmu nanti di GitHub
                    img_url = f"https://raw.githubusercontent.com/USERNAME/REPO/main/photos/{row['Foto']}"
                    st.markdown(f'''
                    <div class="card-container">
                        <div class="photo-box"><img src="{img_url}"></div>
                        <div class="info-box">
                            <h3 style="margin-top:0;">KARTU PESERTA</h3>
                            <hr>
                            <p><b>Nama:</b> {row['Nama']}<br>
                            <b>NISN:</b> {row['NISN']}<br>
                            <b>TTL:</b> {row['TTL']}<br>
                            <b>Kelas:</b> {row['Kelas']}</p>
                        </div>
                    </div>
                    ''', unsafe_allow_html=True)
    except:
        st.error("Data tidak valid. Pastikan kolom sesuai.")

"""Welcome / Home page for the Streamlit frontend."""

import streamlit as st
import requests

from app.config import settings


def render_home_page():
    """Render the welcome/landing page."""

    # --- Header ---
    st.set_page_config(
        page_title=f"{settings.app_name} — Dashboard",
        page_icon="🚗",
        layout="wide",
    )

    st.title("🚗 Sistem Manajemen Keuangan Rental Mobil")
    st.caption(f"v{settings.app_version} | {settings.app_env}")

    st.markdown("---")

    # --- System Status ---
    st.subheader("📡 Status Sistem")

    try:
        response = requests.get(f"{settings.api_base_url}/api/v1/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Status", "✅ Healthy")
            with col2:
                st.metric("API Version", data.get("version", "N/A"))
            with col3:
                st.metric("Environment", data.get("environment", "N/A"))
        else:
            st.error(f"⚠️ API returned status code: {response.status_code}")
    except requests.ConnectionError:
        st.warning("🔌 API belum berjalan. Jalankan backend terlebih dahulu.")
    except Exception as e:
        st.error(f"❌ Error: {e}")

    st.markdown("---")

    # --- Feature Overview ---
    st.subheader("📋 Fitur Utama")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **📥 Manajemen Transaksi**
        - Input pemasukan dan pengeluaran
        - Edit dan hapus transaksi
        - Kategori otomatis (IN/OUT)

        **📊 Dashboard & Grafik**
        - Line Chart tren bulanan
        - Bar Chart perbandingan
        - Pie Chart komposisi pengeluaran
        """)

    with col2:
        st.markdown("""
        **📄 Laporan Keuangan**
        - Laporan harian, mingguan, bulanan
        - Export ke PDF
        - Perhitungan profit otomatis

        **🤖 Prediksi AI**
        - Prediksi pendapatan bulan depan
        - Time series forecasting
        - Akurasi MAPE < 20%
        """)

    st.markdown("---")

    # --- Quick Start ---
    st.subheader("🚀 Quick Start")
    st.info(
        "Untuk memulai, silahkan login atau daftar akun baru melalui menu di sidebar."
    )

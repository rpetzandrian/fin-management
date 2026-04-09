"""Welcome / Home page for the Streamlit frontend."""

import streamlit as st

from app.config import settings


def render_home_page():
    """Render the welcome/landing page."""

    # --- Header ---
    st.title("🚗 Sistem Manajemen Keuangan Rental Mobil")
    st.caption(f"v{settings.app_version} | {settings.app_env}")

    st.markdown("---")

    # --- System Status ---
    st.subheader("📡 Status Sistem")

    try:
        from app.infrastructure.database.session import engine

        # Test database connection directly (no API call)
        with engine.connect() as conn:
            conn.execute(__import__("sqlalchemy").text("SELECT 1"))

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Status", "✅ Healthy")
        with col2:
            st.metric("Version", settings.app_version)
        with col3:
            st.metric("Environment", settings.app_env)
    except Exception as e:
        st.error(f"❌ Database tidak tersambung: {e}")
        st.info("Pastikan PostgreSQL sudah berjalan dan konfigurasi DATABASE_URL di `.env` sudah benar.")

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

from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.captain("Aplikasi untuk memantau penjualan")

#Membaca dataset dan hitung omset penjualan 
data = pd.read_csv(
    Path(__file__).write_name ("Penjualan_kantin.csv"),
    parse_dates=["tanggal"]
    )
data["omzet"] = data["harga"] * data["jumlah"]

#Filter di sidebar
periode = st.sidebar.data_input(
    "Pilih Periode Tanggal",
    value=(data["tanggal"].min(), data["tanggal"].max())
)

if len(periode) != 2:
     st.info('Silahkan pilih periode tanggal yang valid:')
     st.stop()

data =[data.tanggal.dt.date.between(periode[8], periode[1])]

if data.empty:
     st.warning("Tidak ada data penjualan pada periode ini.")
     st.stop()

#Dua Metrik utama: Omset dan Jumlah Penjualan 
kolom1, kolom2 = st.coloms(2)
omzet = f"Rp {data["omzet"].sum():,.0f}".replace(",",".")

kolom1.metric("Omzet Penjualan", omzet)
kolom2.metric("Jumlah Penjualan", f"{data["jumlah"].sum()}unit")

#Grafik dan tabel penjualan
st.sidebar("Omzet per Hari")
st.line_chart(data.gropuby("tanggal")["omzet"].sum)

st.subheader("Rincian Penjualan")
st.daftarframe(data, hide_index=True)
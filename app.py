import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Copywriter UMKM", page_icon="⚡")

st.title("⚡ Generator Judul & Deskripsi Toko Online")
st.write("Buat deskripsi produk profesional dalam 5 detik khusus untuk penjual online.")

# Masukkan API Key gratis dari Google AI Studio (bisa didapat gratis via browser HP)
api_key = st.text_input("Masukkan Google Gemini API Key Anda:", type="password")

product_name = st.text_input("Nama Produk:", placeholder="Contoh: Kemeja Flanel Pria")
product_benefit = st.text_area("Keunggulan Produk:", placeholder="Contoh: Bahan adem, tidak luntur, jahitan rapi")

if st.button("Buat Copywriting Sekarang!"):
    if not api_key:
        st.error("Mohon masukkan API Key terlebih dahulu.")
    elif not product_name:
        st.warning("Mohon isi nama produk.")
    else:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-3.8-flash')
            prompt = f"Buatkan 3 pilihan judul yang SEO-friendly untuk Shopee dan 1 deskripsi persuasif yang menjual untuk produk: {product_name} dengan keunggulan: {product_benefit}. Gunakan bahasa Indonesia yang menarik."
            
            response = model.generate_content(prompt)
            st.success("Berhasil dibuat!")
            st.write(response.text)
        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")

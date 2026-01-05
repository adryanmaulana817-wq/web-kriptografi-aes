import streamlit as st
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

st.set_page_config(
    page_title="Web Kriptografi AES",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Sistem Kriptografi AES")
st.write("Web aplikasi enkripsi dan dekripsi teks menggunakan algoritma AES-128")

# Fungsi enkripsi
def encrypt_aes(plaintext, key):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(plaintext.encode(), AES.block_size))
    return cipher.iv, ciphertext

# Fungsi dekripsi
def decrypt_aes(ciphertext, key, iv):
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return plaintext.decode()

st.divider()

# Input user
plaintext = st.text_area("Masukkan Plaintext")
key_input = st.text_input("Masukkan Kunci (16 karakter)", type="password")

if st.button("🔒 Enkripsi"):
    if len(key_input) != 16:
        st.error("Kunci harus tepat 16 karakter!")
    elif plaintext == "":
        st.warning("Plaintext tidak boleh kosong!")
    else:
        key = key_input.encode()
        iv, encrypted = encrypt_aes(plaintext, key)

        st.success("Enkripsi berhasil!")
        st.session_state["ciphertext"] = encrypted
        st.session_state["iv"] = iv

        st.text("Ciphertext:")
        st.code(encrypted)

# Tombol dekripsi
if "ciphertext" in st.session_state:
    if st.button("🔓 Dekripsi"):
        key = key_input.encode()
        decrypted = decrypt_aes(
            st.session_state["ciphertext"],
            key,
            st.session_state["iv"]
        )
        st.success("Dekripsi berhasil!")
        st.text("Plaintext hasil dekripsi:")
        st.code(decrypted)

import streamlit as st
import qrcode
from io import BytesIO

st.set_page_config(page_title="QR Generator", page_icon="🔳")

st.title("🔳 QR Code Generator")
st.write("Generate beautiful QR codes instantly")

data = st.text_input("Enter URL or Text")

fill_color = st.color_picker("QR color", "#000000")
bg_color = st.color_picker("Background color", "#ffffff")

if st.button("Generate QR"):

    if data:
        qr = qrcode.QRCode(box_size=10, border=4)
        qr.add_data(data)
        qr.make()

        img = qr.make_image(fill_color=fill_color, back_color=bg_color)

        buf = BytesIO()
        img.save(buf, format="PNG")

        st.image(buf.getvalue(), caption="Your QR Code", use_container_width=True)

        st.download_button(
            label="Download QR",
            data=buf.getvalue(),
            file_name="qr_code.png",
            mime="image/png"
        )
    else:
        st.warning("https://github.com/")
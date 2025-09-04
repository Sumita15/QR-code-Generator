import streamlit as st
from utils import generate_qr

# App config
st.set_page_config(page_title="QR-CODE Generator", layout="centered")

st.title("QR-CODE Generator")
st.markdown("Generate QR codes for URL, text, email, WiFi, or contact info.")

# Sidebar Input Type
qr_type = st.sidebar.selectbox("Choose QR Type", ["URL", "Text", "Email", "WiFi", "vCard"])

# Input Fields
data = ""

if qr_type == "URL":
    data = st.text_input("🔗 Enter URL", "https://www.google.com")
elif qr_type == "Text":
    data = st.text_area("✏️ Enter Text", "Hello from Sumita!")
elif qr_type == "Email":
    email = st.text_input("📧 Email")
    subject = st.text_input("Subject", "Hi!")
    body = st.text_area("Body", "This is a test email.")
    data = f"mailto:{email}?subject={subject}&body={body}"
elif qr_type == "WiFi":
    ssid = st.text_input("📶 WiFi SSID")
    password = st.text_input("Password", type="password")
    hidden = st.checkbox("Hidden network", value=False)
    security = st.selectbox("Security", ["WPA", "WEP", "nopass"])
    data = f"WIFI:T:{security};S:{ssid};P:{password};H:{'true' if hidden else 'false'};;"
elif qr_type == "vCard":
    name = st.text_input("Full Name", "Sumita Lakhlan")
    phone = st.text_input("Phone", "+911234567890")
    email = st.text_input("Email", "example@gmail.com")
    org = st.text_input("Organization", "Thapar University")
    data = f"""BEGIN:VCARD
VERSION:3.0
N:{name}
ORG:{org}
TEL:{phone}
EMAIL:{email}
END:VCARD"""

# QR Customization
st.subheader("Customize Size")
box_size = st.slider("Box Size", 5, 20, 10)
border = st.slider("Border", 1, 10, 4)

# Generate QR
if st.button("Generate QR Code"):
    buf = generate_qr(data, box_size=box_size, border=border)

    st.image(buf, caption="Your QR Code")
    st.download_button("📥 Download QR", data=buf, file_name="qr_code.png", mime="image/png")

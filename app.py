import streamlit as st
import os
from vigenere import encrypt_vigenere
from lcg import generate_otp
from strength import check_password_strength

# Set page config
st.set_page_config(
    page_title="Secure Password & OTP System",
    page_icon="🔐",
    layout="centered"
)

# File to store passwords
PASSWORD_FILE = "passwords.txt"

def save_password(service, encrypted_password):
    with open(PASSWORD_FILE, "a") as f:
        f.write(f"{service} | {encrypted_password}\n")

def load_passwords():
    if not os.path.exists(PASSWORD_FILE):
        return []
    with open(PASSWORD_FILE, "r") as f:
        return [line.strip().split(" | ") for line in f.readlines()]

# Title and Introduction
st.title("🔐 Secure Password & OTP System")
st.markdown("""
This application demonstrates basic cryptography concepts:
- **Vigenère Cipher** for password masking.
- **Linear Congruential Generator (LCG)** for OTP generation.
""")

# Create tabs for the two main features
tab1, tab2, tab3 = st.tabs(["🔒 Encrypt & Save", "🔢 Generate & Verify OTP", "📂 My Safe"])

with tab1:
    st.header("Vigenère Cipher Encryption")
    st.markdown("Enter a password and a key to encrypt it. You can also save it to your local safe.")
    
    service_input = st.text_input("Service Name (e.g., Gmail, Facebook)", help="Label for this password.")
    col1, col2 = st.columns(2)
    with col1:
        password_input = st.text_input("Enter Password", type="password", help="The secret you want to hide.")
        if password_input:
            strength = check_password_strength(password_input)
            # Normalize 0-4 score to 0.0-1.0 for progress bar
            st.progress(strength['score'] / 4, text=f"Strength: {strength['score']}/4")
            if not strength['is_strong']:
                for tip in strength['feedback']:
                    st.caption(f":red[{tip}]")
            else:
                st.caption(":green[Strong Password!]")
    with col2:
        key_input = st.text_input("Enter Key", help="The secret key used for encryption. REMEMBER THIS!")
        
    if st.button("Encrypt Password", type="primary"):
        if password_input and key_input:
            encrypted_password = encrypt_vigenere(password_input, key_input)
            st.success("Encryption Successful!")
            st.code(encrypted_password, language="text")
            st.caption(f"Original: {password_input} | Key: {key_input}")
            
            # Store within session state for saving
            st.session_state['last_encrypted'] = encrypted_password
            st.session_state['last_service'] = service_input
        else:
            st.error("Please provide both a password and a key.")

    # Save logic
    if 'last_encrypted' in st.session_state:
        if st.button("Save to My Safe"):
            svc = st.session_state.get('last_service', 'Unknown Service')
            enc = st.session_state['last_encrypted']
            if not svc: svc = "Unknown Service"
            save_password(svc, enc)
            st.toast(f"Saved password for {svc}!", icon="💾")
            del st.session_state['last_encrypted'] # Reset

with tab2:
    st.header("LCG OTP Generator")
    st.markdown("Generate and Verify a 6-digit One-Time Password.")
    
    seed_input = st.number_input("Enter Seed (Integer)", value=12345, step=1, help="The initial state for the generator.")
    
    if st.button("Generate OTP"):
        otp = generate_otp(int(seed_input))
        st.session_state['generated_otp'] = otp
        st.success(f"OTP Generated: {otp}")
    
    st.divider()
    
    st.subheader("Verify OTP")
    otp_verify_input = st.text_input("Enter the OTP you see above", max_chars=6)
    
    if st.button("Verify"):
        if 'generated_otp' in st.session_state:
            real_otp = st.session_state['generated_otp']
            if otp_verify_input == real_otp:
                st.balloons()
                st.success("✅ ACCESS GRANTED: OTP Matches!")
            else:
                st.error(f"❌ ACCESS DENIED: Incorrect OTP. Expected {real_otp}.")
        else:
            st.warning("Please generate an OTP first.")

with tab3:
    st.header("📂 My Safe")
    st.markdown("View your locally stored encrypted passwords.")
    
    passwords = load_passwords()
    if passwords:
        for idx, entry in enumerate(passwords):
            if len(entry) >= 2:
                svc, enc = entry[0], entry[1]
                st.text_input(label=f"Service: {svc}", value=enc, key=f"safe_{idx}", disabled=True)
            else:
                st.text(f"Invalid Entry: {entry}")
    else:
        st.info("No passwords saved yet. Go to 'Encrypt & Save' to add one!")

st.markdown("---")
st.caption("Built with Python & Streamlit | Secure Password Storage & OTP Verification System")

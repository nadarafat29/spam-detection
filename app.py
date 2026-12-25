import streamlit as st
from model.predict import inference

st.title("📧 Spam Message Detector")
st.write("Paste a message to check whether it is spam.")

text = st.text_area("Message", height=150)

if st.button("Check"):
    if not text.strip():
        st.warning("Please enter a message first.")
    else:
        label, confidence = inference(text)
        if label == "Spam":
            st.error(f"🚨 Spam (confidence: {confidence:.1%})")
        else:
            st.success(f"✅ Ham, not spam (confidence: {confidence:.1%})")

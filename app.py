import streamlit as st
import re

st.set_page_config(page_title="AI Text Summarizer", page_icon="✨")
st.title("✨ AI Text Summarizer")
st.write("Periya text-a paste pannu, naan chinna summary-a tharen!")

text = st.text_area("Un text-a inga paste pannu:", height=200)

if st.button("Summarize"):
    if text.strip() == "":
        st.warning("Konjam text kudunga bro!")
    else:
        with st.spinner("Summarize pannitu iruken..."):
            sentences = re.split(r'(?<=[.!?])\s+', text.strip())
            sentences = [s for s in sentences if len(s) > 20]
            if len(sentences) <= 3:
                summary = text
            else:
                summary = " ".join(sentences[:3])
            st.success("Summary ready!")
            st.write(summary)
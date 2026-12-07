import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="AI Text Summarizer", page_icon="✨")
st.title("✨ AI Text Summarizer")
st.write("Periya text-a paste pannu, naan chinna summary-a tharen!")

text = st.text_area("Un text-a inga paste pannu:", height=200)

if st.button("Summarize"):
    if text.strip() == "":
        st.warning("Konjam text kudunga bro!")
    else:
        with st.spinner("Summarize pannitu iruken..."):
            summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
            summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
            st.success("Summary ready!")
            st.write(summary[0]['summary_text'])

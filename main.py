import streamlit as st

from ingest import ingest_pdf
from workflow import app


st.set_page_config(
    page_title="Multi RAG System",
    page_icon="📚",
    layout="wide"
)

st.title("Multi RAG System using LangGraph")

uploaded_file = st.file_uploader(
    "Upload a PDF",
    type="pdf"
)


if uploaded_file:

    if st.button("Process PDF"):

        with st.spinner("Processing PDF..."):

            num_chunks = ingest_pdf(uploaded_file)

        st.success(f"PDF Processed Successfully! {num_chunks} chunks stored.")


question = st.text_input(
    "Ask your question"
)


if question:

    with st.spinner("Generating Answer..."):

        result = app.invoke(
            {
                "question": question
            }
        )

    st.subheader("Answer")

    st.write(result["generation"])
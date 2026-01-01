import streamlit as st
from langchain_community.llms import Ollama

st.set_page_config(page_title="Resume & Interview Q&A Assistant")
st.title("📄 Resume & Interview Q&A Assistant")

resume = st.text_area("Paste your Resume here", height=150)
jd = st.text_area("Paste Job Description here", height=150)
question = st.text_input("Ask your question")

if st.button("Get Answer"):
    if resume and jd and question:

        st.info("⏳ Please wait... Generating answer")

        llm = Ollama(
            model="phi3",
            temperature=0.2
        )

        prompt = f"""
        Resume summary:
        {resume[:500]}

        Job requirement:
        {jd[:300]}

        Question:
        {question}

        Answer in 5-6 simple sentences.
        """

        answer = llm.invoke(prompt)

        st.success("✅ Answer")
        st.write(answer)

    else:
        st.warning("Fill all fields")


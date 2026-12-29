import streamlit as st
from agents import llm

def show_followup(report):
    st.subheader("Follow-up questions")
    key = str(hash(report))
    if st.button("Suggest questions"):
        st.session_state["s" + key] = llm.invoke(
            "Suggest 3 short follow-up questions on this report:\n\n" + report).content
    st.markdown(st.session_state.get("s" + key, ""))

    q = st.text_input("Ask about this report", key="q" + key)
    if st.button("Ask") and q.strip():
        st.markdown(llm.invoke([
            ("system", "Answer using only the report. If it is not covered, say so."),
            ("human", f"Report:\n{report}\n\nQuestion: {q}"),
        ]).content)
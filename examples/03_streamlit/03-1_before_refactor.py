import streamlit as st

st.title("Streamlit 입력 연습")
st.caption("입력한 질문을 화면에 표시해요.")

question = st.text_input("질문", placeholder="가상환경은 왜 만드나요?")
if question.strip():
    st.text(question)

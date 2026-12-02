"""LangChain 응답을 읽고 이전 문답을 이어 가는 최종 챗봇이에요."""

import streamlit as st

from examples.chat_chain import answer, live_model
from examples.sdk_chat import ChatError


st.set_page_config(page_title="가상환경 챗봇")
st.title("가상환경 챗봇")

with st.sidebar:
    st.caption("채팅 기록은 이 탭에 저장해요.")
    st.warning("새 질문과 이전 문답을 Claude API에 보내요. API 비용이 들 수 있어요.")

# 같은 세션의 문답을 서버에서 꺼내 화면에 다시 그려요.
messages = st.session_state.setdefault("messages", [])
for role, content in messages:
    st.chat_message(role).text(content)

question = st.chat_input("질문을 입력하세요")
if question is not None:
    question = question.strip()
    if not question:
        st.info("질문을 입력하세요.")
    else:
        st.chat_message("user").text(question)
        try:
            model = live_model()
            # 새 질문과 이전 문답을 함께 보내요.
            _, result = answer(model, question, messages)
        except ChatError as error:
            st.error(str(error))
        else:
            # JSON의 answer를 답변 말풍선에 쓰고 성공한 문답을 기록해요.
            reply = result["answer"]
            st.chat_message("assistant").text(reply)
            messages.extend([("user", question), ("assistant", reply)])

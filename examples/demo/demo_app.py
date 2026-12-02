"""demo 폴더의 두 LangChain 예제에 Streamlit 화면을 입힌 앱이에요.

실행: python -m streamlit run examples/demo/demo_app.py
- 자유 질문 탭: langchain_call.py처럼 답을 글 그대로 받아요.
- 메뉴 추천 탭: structured_menu.py처럼 답을 한식·중식·일식 형식으로 받아요.
"""

from os import getenv
from pathlib import Path

import streamlit as st
from anthropic import AnthropicError
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

MODEL = "claude-haiku-4-5"
load_dotenv(Path(__file__).resolve().parents[2] / ".env")


# ---------- 데이터 형식 (structured_menu.py와 같아요) ----------
class Menu(BaseModel):
    name: str = Field(description="메뉴 이름")
    reason: str = Field(description="추천 이유 한 문장")


class MenuRecommendation(BaseModel):
    korean: list[Menu] = Field(description="한식 메뉴 2개")
    chinese: list[Menu] = Field(description="중식 메뉴 2개")
    japanese: list[Menu] = Field(description="일식 메뉴 2개")


# ---------- 체인 만들기 ----------
@st.cache_resource
def text_chain():
    # langchain_call.py와 같은 체인: prompt → model → 문자열
    prompt = ChatPromptTemplate.from_messages([
        ("system", "코딩관련된것이라면 반드시 코드도 함께 제시"),
        ("human", "{question}"),
    ])
    model = ChatAnthropic(model=MODEL, max_tokens=1000, max_retries=0, timeout=30)
    return prompt | model | StrOutputParser()


@st.cache_resource
def menu_chain():
    # structured_menu.py와 같은 체인: prompt → 형식을 묶은 model → MenuRecommendation 객체
    prompt = ChatPromptTemplate.from_messages([
        ("system", "당신은 메뉴 추천 도우미입니다. 한국어로 답하세요."),
        ("human", "{question}"),
    ])
    model = ChatAnthropic(model=MODEL, max_tokens=1000, max_retries=0, timeout=30)
    return prompt | model.with_structured_output(MenuRecommendation)


# ---------- 화면 ----------
st.set_page_config(page_title="LangChain 데모", page_icon="🦜")
st.title("🦜 LangChain 데모")

with st.sidebar:
    st.caption(f"모델: `{MODEL}`")
    st.warning("버튼을 누를 때마다 Claude API에 요청해요. API 비용이 들 수 있어요.")

if not getenv("ANTHROPIC_API_KEY"):
    st.error("실습 폴더의 .env에 ANTHROPIC_API_KEY를 넣어 주세요.")
    st.stop()

free_tab, menu_tab = st.tabs(["💬 자유 질문", "🍽️ 메뉴 추천"])

# 탭 1: 답을 글 그대로 받아요.
with free_tab:
    with st.form("free_form"):
        question = st.text_area("질문", value="LangChain은 무엇인가요?")
        asked = st.form_submit_button("질문하기", type="primary")

    if asked and question.strip():
        try:
            with st.spinner("Claude가 답을 쓰는 중이에요."):
                st.session_state["free_answer"] = text_chain().invoke({"question": question.strip()})
        except AnthropicError:
            st.error("Claude 응답을 받지 못했어요. API 키와 인터넷 연결을 확인해 주세요.")

    if "free_answer" in st.session_state:
        st.markdown(st.session_state["free_answer"])

# 탭 2: 답을 정해진 형식(MenuRecommendation)으로 받아요.
with menu_tab:
    with st.form("menu_form"):
        request = st.text_input("어떤 메뉴를 추천받을까요?", value="오늘 저녁 메뉴 추천해줘")
        recommended = st.form_submit_button("추천 받기", type="primary")

    if recommended and request.strip():
        try:
            with st.spinner("메뉴를 고르는 중이에요."):
                st.session_state["menu_result"] = menu_chain().invoke({"question": request.strip()})
        except AnthropicError:
            st.error("Claude 응답을 받지 못했어요. API 키와 인터넷 연결을 확인해 주세요.")
        except ValueError:
            st.error("응답이 정해진 형식과 달라요. 추천 받기를 다시 눌러 주세요.")

    result = st.session_state.get("menu_result")
    if result is not None:
        # 형식이 정해져 있어서 카테고리별로 바로 꺼내 열에 나눠 보여 줄 수 있어요.
        columns = st.columns(3)
        for column, (label, menus) in zip(
            columns, [("🍚 한식", result.korean), ("🥟 중식", result.chinese), ("🍣 일식", result.japanese)]
        ):
            with column:
                st.subheader(label)
                for menu in menus:
                    with st.container(border=True):
                        st.markdown(f"**{menu.name}**")
                        st.caption(menu.reason)

        with st.expander("JSON으로 보기"):
            st.json(result.model_dump())

"""추천 응답을 JSON으로 읽고 음식 종류로 골라 보는 실습이에요."""

import streamlit as st
from anthropic import AnthropicError
from langchain_anthropic import ChatAnthropic
from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langsmith import tracing_context

from examples.sdk_chat import API_URL, MODEL, ChatError, read_api_key


CATEGORIES = ("한식", "중식", "일식")
prompt = ChatPromptTemplate.from_messages([
    ("system", '요청에 맞는 음식을 한식, 중식, 일식에서 각각 두 가지씩 추천하세요. '
               '설명이나 코드 블록 없이 JSON 객체 하나만 보내세요. '
               'items 배열에 각 음식의 category와 name을 넣으세요. '
               'category는 한식, 중식, 일식 중 하나이고 name은 한국어 메뉴 이름이에요. '
               '형식 예시: {{"items": [{{"category": "한식", "name": "비빔밥"}}]}}'),
    ("human", "{request}"),
])


def recommend_food(request):
    model = ChatAnthropic(
        model=MODEL, api_key=read_api_key(), base_url=API_URL,
        max_tokens=500, max_retries=0, timeout=30,
    )
    # Claude의 JSON 답변을 파이썬 딕셔너리로 읽어요.
    chain = prompt | model | JsonOutputParser()
    with tracing_context(enabled=False):
        result = chain.invoke({"request": request})

    # JSON 문법이 맞아도 분류와 음식 이름이 있어야 필터에 쓸 수 있어요.
    items = result.get("items") if isinstance(result, dict) else None
    if not isinstance(items, list) or not items or set(result) != {"items"}:
        raise ValueError("items 배열이 필요해요.")
    for item in items:
        if (
            not isinstance(item, dict)
            or set(item) != {"category", "name"}
            or item["category"] not in CATEGORIES
            or not isinstance(item["name"], str)
            or not item["name"].strip()
        ):
            raise ValueError("음식마다 분류와 이름이 필요해요.")
    return result


st.set_page_config(page_title="오늘 뭐 먹지?")
st.title("오늘 뭐 먹지?")
st.caption("Claude 응답에서 음식 종류와 이름을 읽어요. 필터를 바꿀 때는 저장한 목록만 써요.")

with st.form("recommendation_form"):
    request = st.text_input("어떤 음식이 먹고 싶나요?", value="오늘 저녁에 먹기 좋은 메뉴")
    st.caption("추천 받기를 누르면 Claude API에 한 번 요청해요. API 비용이 들 수 있어요.")
    submitted = st.form_submit_button("추천 받기", type="primary")

if submitted:
    if not request.strip():
        st.info("먹고 싶은 음식이나 상황을 적어 주세요.")
    else:
        try:
            with st.spinner("음식을 고르는 중이에요."):
                result = recommend_food(request.strip())
        except ChatError:
            st.error("API 키를 읽지 못했어요. 실습 폴더의 .env에 ANTHROPIC_API_KEY를 넣어 주세요.")
        except AnthropicError:
            st.error("Claude 응답을 받지 못했어요. API 키와 인터넷 연결을 확인해 주세요.")
        except (OutputParserException, ValueError):
            st.error("응답에서 음식 종류와 이름을 읽지 못했어요. 추천 받기를 다시 눌러 주세요.")
        else:
            st.session_state["recommendation"] = {"result": result, "show_json": False}

saved = st.session_state.get("recommendation")
if saved is not None:
    category = st.radio("음식 종류", ("전체", *CATEGORIES), horizontal=True)
    # 추천 버튼을 다시 누르기 전까지 이 목록에 필터만 적용해요.
    items = saved["result"]["items"]
    filtered = [item for item in items if category == "전체" or item["category"] == category]
    if filtered:
        rows = [{"분류": item["category"], "음식 이름": item["name"]} for item in filtered]
        st.dataframe(rows, hide_index=True)
    else:
        st.info(f"추천 목록에 {category} 메뉴가 없어요.")

    if st.button("출력 결과 보기"):
        saved["show_json"] = True
    if saved["show_json"]:
        st.caption("Claude 응답에서 읽은 전체 추천 목록이에요.")
        st.json(saved["result"])

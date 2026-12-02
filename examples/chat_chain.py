"""콘솔과 Streamlit이 함께 쓰는 응답 함수입니다."""

import json

from anthropic import AnthropicError
from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langsmith import tracing_context

from .sdk_chat import API_URL, MODEL, ChatError, read_api_key


prompt = ChatPromptTemplate.from_messages([
    ("system", '쉬운 한국어로 답하세요. JSON 객체 하나만 보내세요. '
               '"answer"에는 짧은 설명을, "example"에는 명령이나 예시를 문자열로 넣으세요.'),
    MessagesPlaceholder("history"),
    ("human", "{question}"),
])


def reject_json_constant(value):
    # 표준 JSON에는 NaN과 Infinity가 없어요.
    raise ValueError(value)


def model_response(chain, question, history=None):
    """이전 문답과 새 질문을 보내고 응답 원문을 받아요."""
    question = question.strip()
    if not question:
        raise ChatError("질문을 입력하세요.")

    with tracing_context(enabled=False):
        try:
            message = chain.invoke({"question": question, "history": history or []})
        except AnthropicError:
            raise ChatError("Claude 응답을 받지 못했어요. API 키와 연결 상태를 확인하세요.") from None
    return message.text


def parse_answer(raw_json, parser):
    """JSON 문법을 검사한 뒤 파서가 읽은 두 필드를 확인해요."""
    try:
        # JsonOutputParser가 미완성 JSON을 보정하기 전에 원문의 문법을 검사해요.
        json.loads(raw_json, parse_constant=reject_json_constant)
        with tracing_context(enabled=False):
            result = parser.invoke(raw_json)
    except (ValueError, OutputParserException):
        raise ChatError("모델 응답에 JSON 문법 오류가 있어요.") from None

    if not isinstance(result, dict):
        raise ChatError("모델 응답이 JSON 객체여야 해요.")
    for field in ("answer", "example"):
        value = result.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ChatError(f"모델 응답의 {field}에 빈칸이 아닌 문자열을 넣어야 해요.")
    return result


def answer(model, question, history=None):
    """같은 모델 응답에서 JSON 원문과 파싱한 dict를 돌려줘요."""
    raw_json = model_response(prompt | model, question, history)
    return raw_json, parse_answer(raw_json, JsonOutputParser())


def live_model(model=MODEL):
    # 키를 읽고 요청에 쓸 Claude 모델과 JSON 형식을 준비해요.
    from langchain_anthropic import ChatAnthropic

    return ChatAnthropic(
        model=model, api_key=read_api_key(), base_url=API_URL, max_tokens=500, max_retries=0, timeout=30,
    ).bind(
        output_config={
            "format": {
                "type": "json_schema",
                "schema": {
                    "type": "object",
                    "properties": {"answer": {"type": "string"}, "example": {"type": "string"}},
                    "required": ["answer", "example"],
                    "additionalProperties": False,
                },
            },
        },
    )

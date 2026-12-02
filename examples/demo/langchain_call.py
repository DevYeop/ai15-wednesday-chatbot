"""LangChain으로 Claude를 한 번 호출하는 데모입니다.

실행: python examples/demo/langchain_call.py "질문"
질문을 생략하면 기본 질문을 보냅니다.
"""

import sys
from os import getenv
from pathlib import Path

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# 어느 폴더에서 실행해도 실습 폴더의 .env를 읽어요.
load_dotenv(Path(__file__).resolve().parents[2] / ".env")
if not getenv("ANTHROPIC_API_KEY"):
    raise SystemExit("실습 폴더의 .env에 ANTHROPIC_API_KEY를 넣어 주세요.")

question = " ".join(sys.argv[1:]) or "LangChain은 무엇인가요?"

# 1) 프롬프트: 시스템 지시와 사용자 질문 자리를 정해요.
prompt = ChatPromptTemplate.from_messages([
    ("system", "코딩관련된것이라면 반드시 코드도 함께 제시"),
    ("human", "{question}"),
])

# 2) 모델: 요청을 보낼 Claude 모델과 옵션이에요.
model = ChatAnthropic(model="claude-haiku-4-5", max_tokens=300, max_retries=0, timeout=30)

# 3) 체인: 프롬프트 → 모델 → 문자열 파서 순서로 연결해요.
chain = prompt | model | StrOutputParser()

print(f"질문: {question}")
print(f"답변: {chain.invoke({'question': question})}")

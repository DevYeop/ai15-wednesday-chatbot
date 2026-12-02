"""LangChain으로 Claude 답변을 정해진 데이터 형식에 맞춰 받는 데모입니다.

실행: python examples/demo/structured_menu.py "오늘 저녁 메뉴 추천해줘"
답변을 글 그대로 받지 않고, 아래 MenuRecommendation 형식(한식·중식·일식)으로 받아요.
"""

import json
import sys
from os import getenv
from pathlib import Path

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
if not getenv("ANTHROPIC_API_KEY"):
    raise SystemExit("실습 폴더의 .env에 ANTHROPIC_API_KEY를 넣어 주세요.")


# 1) 데이터 형식: 받고 싶은 답의 모양을 Pydantic 클래스로 정해요.
class Menu(BaseModel):
    name: str = Field(description="메뉴 이름")
    reason: str = Field(description="추천 이유 한 문장")


class MenuRecommendation(BaseModel):
    korean: list[Menu] = Field(description="한식 메뉴 2개")
    chinese: list[Menu] = Field(description="중식 메뉴 2개")
    japanese: list[Menu] = Field(description="일식 메뉴 2개")


# 2) 프롬프트: 질문만 넣으면 돼요. 형식은 아래 with_structured_output이 알려 줘요.
prompt = ChatPromptTemplate.from_messages([
    ("system", "당신은 메뉴 추천 도우미입니다. 한국어로 답하세요."),
    ("human", "{question}"),
])

# 3) 모델 + 형식: 모델이 MenuRecommendation 모양으로만 답하게 묶어요.
model = ChatAnthropic(model="claude-haiku-4-5", max_tokens=1000, max_retries=0, timeout=30)
structured_model = model.with_structured_output(MenuRecommendation)

chain = prompt | structured_model

question = " ".join(sys.argv[1:]) or "오늘 저녁 메뉴 추천해줘"
result = chain.invoke({"question": question})  # 결과는 글이 아니라 MenuRecommendation 객체예요.

print(f"질문: {question}\n")
for label, menus in [("한식", result.korean), ("중식", result.chinese), ("일식", result.japanese)]:
    print(f"[{label}]")
    for menu in menus:
        print(f"  - {menu.name}: {menu.reason}")

# 같은 데이터를 JSON으로도 볼 수 있어요. 다른 프로그램에 넘길 때 이 형태를 써요.
print("\nJSON:")
print(json.dumps(result.model_dump(), ensure_ascii=False, indent=2))

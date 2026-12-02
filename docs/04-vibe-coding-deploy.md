# 가상환경 챗봇 만들고 배포하기

학생용 저장소를 **Fork**하고 내 포크를 복제하세요. 바이브코딩 도구에서 `demos/week-01-wednesday-chatbot`을 엽니다. [학생용 저장소](https://github.com/DevYeop/ai15-student-demos)

## 내 LLM 모듈 만들기

콘솔에서 Claude에게 질문 한 번을 보내는 함수부터 만들어 보세요. 모델 설정과 답변 형식을 정한 뒤 그 함수를 Streamlit 화면에 연결합니다.

```text
app.py와 examples/chat_chain.py를 참고해 가상환경 질문을 받는 Streamlit 앱을 만들어 줘. 시스템 프롬프트에 초보자용 답변 방식을 적고, 모델 이름과 max_tokens를 정해서 LangChain의 ChatAnthropic으로 실제 Claude API에 요청해 줘. 화면에는 한국어 답변 한 줄을 표시해 줘. 설명과 예시를 따로 쓸 때만 JSON 필드와 파서를 붙여 줘. ANTHROPIC_API_KEY는 로컬 .env 또는 서버 환경 변수에서 읽고, 키를 채팅·콘솔·Git에 복사하거나 출력하지 마.
```

## 코드 읽기 꿀팁 · AI에게 구조 브리핑 받기

앱을 만들었으면 파일 역할과 입력, 모델 호출, 출력부터 확인하세요. 바이브코딩 도구에 아래 문장을 보내세요.

```text
이 앱의 주요 파일 경로·실제 줄 범위·역할을 Markdown 표로 정리해 줘.
질문 입력부터 모델 호출과 답변 표시까지는 Mermaid 흐름도로 그려 줘.
```

수업용 코드를 같은 방식으로 읽으면 아래와 같습니다.

| 파일 | 줄 | 역할 |
|---|---|---|
| [`app.py`](../app.py#L21-L31) | 21–31 | 새 질문과 이전 문답을 답변 함수에 넘겨요. |
| [`examples/chat_chain.py`](../examples/chat_chain.py#L27-L38) | 27–38 | `chain.invoke()`로 Claude API에 질문을 보내고 응답 원문을 받아요. |
| [`examples/chat_chain.py`](../examples/chat_chain.py#L60-L63) | 60–63 | 모델 응답 한 건을 읽어 JSON 원문과 `dict`를 돌려줘요. |
| [`app.py`](../app.py#L35-L38) | 35–38 | `answer`를 말풍선에 보여 주고 문답을 저장해요. |

```mermaid
flowchart LR
    A[Streamlit 질문 입력] --> B[LangChain 프롬프트와 대화 기록]
    B --> C[Claude API]
    C --> D[JSON 파서]
    D --> E[Streamlit 답변 말풍선과 기록]
```

내 코드에서도 표에 적힌 파일과 줄을 직접 열어 질문 입력, 모델 호출, 응답 읽기, 화면 표시가 어떻게 이어지는지 확인하세요.

## 실행부터 배포까지

1. **내 PC에서 실행**. 실습 폴더에 `.env`를 설정하고 가상환경에서 `python -m streamlit run app.py`를 실행하세요. “가상환경은 왜 만드나요?”를 보내 Claude 답변을 확인하세요. [설치와 실행](../README.md#직접-설치하고-실행하기)
2. **GitHub에 커밋하고 푸시**. VS Code의 **소스 제어**에서 바꾼 실습 파일만 골라 커밋하고 내 포크에 푸시하세요. `.env`와 `.venv/`는 Git에서 제외합니다. GitHub에서 새 커밋이 보이는지 확인하세요.
3. **Vercel에서 프로젝트 연결**. 내 포크를 가져오고 배포 브랜치를 `main`, **Root Directory**를 `demos/week-01-wednesday-chatbot`으로 설정하세요. 수업 저장소의 `pyproject.toml`, `vercel_app.py`, `vercel_pages.py`를 사용하면 Vercel에서도 기존 챗봇과 음식 추천 앱을 엽니다. [Vercel GitHub 연동](https://vercel.com/docs/git/vercel-for-github)

## Vercel에 환경 변수 등록하기

로컬 `.env`의 `ANTHROPIC_API_KEY`를 Vercel에 서버 환경 변수로 등록하세요. 키 값은 Vercel 입력란에만 넣고 채팅·콘솔·Git에 복사하거나 출력하지 마세요.

| 방법 | 따라 할 일 |
|---|---|
| 직접 등록 | Vercel에서 내 프로젝트의 **Settings → Environment Variables**를 엽니다. 이름에 `ANTHROPIC_API_KEY`, 값에 내 키를 입력하고 필요한 **Production** 또는 **Preview** 환경을 선택해 저장하세요. |
| Ego Lite로 에이전트에게 맡기기 | 파일명, 변수명, 내 프로젝트와 대상 환경을 알려 주세요. 에이전트가 로컬 파일을 읽고 해당 Vercel 입력란에 값을 등록합니다. |

> 로컬 .env의 ANTHROPIC_API_KEY를 읽어 줘. Ego Lite로 내 Vercel 프로젝트 [프로젝트 이름]과 [Production 또는 Preview]를 확인하고 그 환경의 입력란에 직접 등록해 줘. 값은 화면 공유·채팅·로그·Git에 남기지 말고, 새 Git 배포가 Ready이고 방금 올린 커밋과 일치하는지 확인해 줘.

환경 변수를 저장한 다음 새로 배포해야 서버가 읽습니다. 기존 배포가 있다면 **Deployments**에서 해당 커밋을 다시 배포하세요. 배포 상태가 **Ready**이고 커밋이 맞으면 배포 주소에서 질문을 보내 Claude 답변을 확인하세요. [Vercel 환경 변수](https://vercel.com/docs/environment-variables)

## 다른 프로젝트에서 응용하기

새 프로젝트에서 중고거래 판매 글 작성기처럼 다른 앱을 만들어 보세요. Streamlit에서 품목·상태·가격을 받고, LangChain 모듈이 제목과 본문을 만들어 화면에 나눠 보여 주게 해 보세요. 내 PC에서 확인한 뒤 GitHub에 커밋하고 푸시합니다. Vercel에 그 저장소를 연결하고 서버 환경 변수를 등록한 뒤 새 배포에서 입력과 결과를 확인하세요.

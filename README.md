# 수요일 실습 · 가상환경 챗봇

가상환경이 왜 필요한지 알아보고, 그 질문에 Claude가 답하는 챗봇을 만듭니다. 콘솔에서 모델 호출과 응답 읽기를 익힌 다음, 같은 코드를 Streamlit 화면에 연결하고 Vercel에 배포합니다.

## 주제별 실습 안내

- [Claude SDK로 질문 보내기](docs/01-claude-sdk.md)
- [LangChain에서 모델 앞뒤에 단계 붙이기](docs/02-langchain.md)
- [Streamlit으로 입력과 답변 보여 주기](docs/03-streamlit.md)
- [가상환경 챗봇 만들고 배포하기](docs/04-vibe-coding-deploy.md)

## 직접 설치하고 실행하기

프로젝트마다 필요한 라이브러리와 버전이 다릅니다. 이 폴더의 `.venv`에 패키지를 설치하면 다른 프로젝트의 Python 환경에 영향을 주지 않아요. 설치와 실행에 같은 Python을 쓰면 VS Code와 터미널에서도 같은 패키지를 읽습니다.

VS Code로 `app.py`와 `requirements.txt`가 있는 `demos/week-01-wednesday-chatbot`을 여세요. 터미널에서 Python 3.11로 가상환경을 만들고 패키지를 설치합니다. 이미 이 폴더에 Python 3.11로 만든 `.venv`가 있다면 설치부터 진행하세요.

| 터미널 | 가상환경 만들기 | 패키지 설치 |
|---|---|---|
| Windows PowerShell | `py -3.11 -m venv .venv` | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| Windows Git Bash | `py -3.11 -m venv .venv` | `./.venv/Scripts/python.exe -m pip install -r requirements.txt` |
| Mac | `python3.11 -m venv .venv` | `.venv/bin/python -m pip install -r requirements.txt` |

Windows에서 `py`가 없다면 `python --version`에서 3.11인지 확인하고 `python -m venv .venv`를 실행하세요.

[VS Code에서 이 폴더의 `.venv`를 선택하세요](VSCODE.md#실습-폴더-열고-가상환경-고르기). 설정을 맡기려면 Claude Code 채팅에서 `/setup-wednesday-chatbot-env`를 실행하세요. [환경 설정 스킬](.claude/skills/setup-wednesday-chatbot-env/SKILL.md)

## Claude API 키 연결하기

실습 폴더에서 `.env.example`을 `.env`로 복사하고 키 이름 `ANTHROPIC_API_KEY` 옆에 본인 키를 입력하세요. 키가 아직 없으면 03-1과 06에서 입력과 화면 배치를 먼저 익히고, 키를 설정한 뒤 API 예제로 넘어가세요. 키를 채팅이나 콘솔에 복사하거나 출력하지 마세요. `.env`와 `.venv/`는 Git에서 제외합니다.

## 코드 읽는 순서

| 순서 | 파일 | 찾아볼 코드 |
|---|---|---|
| Claude SDK | [01-1](examples/01_claude_sdk/01-1_before_refactor.py) → [01-2](examples/01_claude_sdk/01-2_after_refactor.py) | `.env`와 직접 호출을 살펴보고, 같은 요청을 공용 `get_reply()`로 보냅니다. |
| LangChain | [02-1](examples/02_langchain/02-1_before_refactor.py) → [02-2](examples/02_langchain/02-2_after_refactor.py) → [02-3](examples/02_langchain/02-3_rag_taste.py) | 프롬프트와 모델을 연결하고 JSON 원문과 `dict`를 비교합니다. 마지막에 질문과 함께 보낼 근거를 찾아봅니다. |
| Streamlit | [03-1](examples/03_streamlit/03-1_before_refactor.py) → [06](examples/03_streamlit/06_streamlit_layout.py) → [03-2](examples/03_streamlit/03-2_after_refactor.py) | 입력과 화면 배치를 실습하고, 답변 모듈과 같은 탭의 대화 기록을 연결합니다. |
| 완성본 | [가상환경 챗봇](app.py) · [음식 추천 앱](app2.py) | 답변을 말풍선으로 표시하거나 추천 목록을 표와 JSON으로 확인합니다. |

01-1에서 모델 이름과 질문을 찾아보세요. 02-2에서는 Claude가 보낸 JSON에서 `answer`와 `example`을 꺼냅니다. 이 구조를 참고해 내 앱의 시스템 프롬프트, 모델 이름과 `max_tokens`, 응답 형식을 정해 보세요.

콘솔 예제는 VS Code의 **Run Python File**로 실행하세요. 웹 앱을 열 때는 `.venv`가 활성화된 터미널에서 `python -m streamlit run app.py`를 실행하세요. 활성화되지 않았다면 위 설치 명령에서 `-m pip install -r requirements.txt`를 `-m streamlit run app.py`로 바꿔 실행하면 됩니다. 터미널에 표시된 **Local URL**을 여세요. “가상환경은 왜 만드나요?”를 보내 Claude 답변을 확인한 뒤, 같은 탭에서 한 번 더 질문해 대화가 이어지는지 보세요.

[02-3 RAG 예제](examples/02_langchain/02-3_rag_taste.py)는 모델을 부르기 전에 관련 문장을 찾아 질문과 함께 보냅니다. “주차 요금은 얼마인가요?”처럼 자료에 없는 질문을 넣으면 근거가 없다는 안내가 나옵니다.

[음식 추천 앱](app2.py)은 Claude가 준 목록을 저장하고 한식·중식·일식 필터를 적용합니다. **출력 결과 보기**로 파서가 읽은 JSON을 확인해 보세요.

## VS Code에서 내 GitHub에 올리기

학생용 저장소를 **Fork**한 뒤 내 포크를 VS Code로 복제하세요. **소스 제어**에서 수정한 실습 파일만 골라 커밋하고 푸시합니다. GitHub에서 내 포크를 열어 새 커밋과 실습 폴더를 확인하세요.

## Vercel에서 Streamlit 챗봇 배포하기

GitHub에 푸시한 다음 Vercel에서 내 포크를 가져오세요. 배포 브랜치는 `main`, **Root Directory**는 `demos/week-01-wednesday-chatbot`입니다. Vercel은 Python 3.12에서 `pyproject.toml`의 진입점 `vercel_app.py`를 실행합니다. `vercel_pages.py`가 **가상환경 챗봇**(`app.py`)과 **오늘 뭐 먹지?**(`app2.py`)를 연결합니다.

수업용 공개 배포에서 두 앱의 화면을 확인할 수 있습니다. [가상환경 챗봇](https://ai15-week1-wednesday-chatbot.vercel.app/) · [오늘 뭐 먹지?](https://ai15-week1-wednesday-chatbot.vercel.app/food)

로컬 `.env`의 키는 내 Vercel 프로젝트의 **Environment Variables**에 서버 환경 변수로 따로 등록합니다. 필요한 **Production** 또는 **Preview** 환경에 저장하고 새로 배포하세요. **Deployments**에서 상태가 **Ready**인지, 방금 푸시한 커밋이 맞는지 확인한 뒤 앱에서 질문을 보내 보세요. [환경 변수 등록 두 가지 방법](docs/04-vibe-coding-deploy.md#vercel에-환경-변수-등록하기)

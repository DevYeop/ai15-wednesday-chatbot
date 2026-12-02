# VS Code에서 02-2 예제 열기

## 실습 폴더 열고 가상환경 고르기

1. VS Code의 **파일 → 폴더 열기**에서 `demos/week-01-wednesday-chatbot`을 여세요. 탐색기에 `app.py`와 `requirements.txt`가 보이면 맞는 폴더입니다.
2. 왼쪽 **확장**에서 Microsoft의 **Python**을 설치하세요. 검색창에 `@id:ms-python.python`을 넣으면 찾을 수 있습니다.
3. [설치 안내](README.md#직접-설치하고-실행하기)에 따라 이 폴더 안에 Python 3.11 `.venv`를 만들고 패키지를 설치하세요.
4. 명령 팔레트(Windows `Ctrl+Shift+P`, Mac `Cmd+Shift+P`)에서 **Python: Select Interpreter**를 검색하고 실습 폴더의 `.venv`를 고르세요. 목록에 없으면 **Enter interpreter path**에서 Windows는 `.venv\Scripts\python.exe`, Mac은 `.venv/bin/python`을 선택하세요.

## 콘솔에서 Claude 응답 확인하기

[API 키 설정](README.md#claude-api-키-연결하기)을 마친 뒤 탐색기에서 `examples/02_langchain/02-2_after_refactor.py`를 여세요. 편집기 오른쪽 위의 **Run Python File**을 누르면 선택한 가상환경으로 파일이 실행됩니다. 터미널에서 Claude가 보낸 JSON 원문과 파서가 읽은 `dict`를 비교하고, 설명과 예시가 따로 출력되는지 확인하세요.

## Claude Code로 도움 받기

Claude Code 채팅에 “수요일 챗봇 실습 폴더에 가상환경을 설정하고 VS Code에서 그 환경으로 02-2를 실행하는 방법을 알려 줘.”라고 요청하거나 `/setup-wednesday-chatbot-env`를 실행하세요. Claude Code 로그인과 예제에 사용하는 Claude API 키는 별개입니다. [Claude Code VS Code 안내](https://code.claude.com/docs/en/vs-code)

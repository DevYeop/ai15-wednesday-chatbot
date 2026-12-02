# 수요일 챗봇 실습

최종 Streamlit 앱은 가상환경 챗봇 `app.py`와 음식 추천 앱 `app2.py`입니다. 콘솔에서 Claude SDK로 모델에 요청하고, LangChain의 `prompt | model`과 JSON 파서를 익힌 뒤 공용 모듈을 화면에 연결합니다. 03-1은 입력한 글을 보여 주고 03-2는 같은 탭의 문답을 세션에 저장합니다.

실습 환경이나 VS Code 실행을 도와 달라고 하면 [환경 설정 스킬](.claude/skills/setup-wednesday-chatbot-env/SKILL.md), [README](README.md), [VS Code 안내](VSCODE.md)를 사용합니다. 패키지 설치와 로컬 실행은 실습 폴더의 Python 3.11 `.venv`로 합니다. 키가 필요하면 실습 폴더의 `.env`부터 설정하도록 안내합니다. API 호출 없이 확인할 때는 03-1·06의 화면이나 모의 응답을 쓰는 자동 테스트를 사용합니다.

실행 코드는 `ANTHROPIC_API_KEY`를 서버 환경 변수 또는 로컬 `.env`에서 읽습니다. 키를 채팅·콘솔·Git에 복사하거나 출력하지 않습니다. 배포는 GitHub에 커밋하고 푸시한 뒤 진행합니다. [Vercel 환경 변수 안내](docs/04-vibe-coding-deploy.md#vercel에-환경-변수-등록하기)

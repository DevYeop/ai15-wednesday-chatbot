# Streamlit으로 입력과 답변 보여 주기

03-1에서 `st.text_input()`에 글을 넣고 입력한 내용이 본문에 보이는지 확인하세요. 06에서는 제목, 사이드바, `st.columns()`가 각각 화면의 어디에 놓이는지 찾아보세요. [03-1 입력 예제](../examples/03_streamlit/03-1_before_refactor.py) · [06 레이아웃](../examples/03_streamlit/06_streamlit_layout.py)

키를 설정한 뒤 03-2에서 같은 탭에 질문을 두 번 보내세요. Streamlit은 입력할 때마다 코드를 처음부터 실행해요. `st.session_state`에 문답을 저장해 두면 이전 말풍선을 다시 그릴 수 있습니다. 새 질문과 이전 문답을 공용 `answer()`에 보내는 줄도 찾아보세요. [03-2 채팅 입력과 기록](../examples/03_streamlit/03-2_after_refactor.py)

`.env`를 설정한 뒤 최종 앱을 열어 질문해 보세요. `st.chat_input()`으로 받은 질문과 대화 기록을 LangChain 모듈에 넘기고, Claude 응답에서 읽은 `answer`를 말풍선으로 보여 줍니다. 같은 탭에서 이어서 질문해 문답이 남는지 확인하세요. [최종 챗봇](../app.py)

음식 추천 앱에서 **추천 받기**를 누르면 Claude가 만든 목록이 나와요. **출력 결과 보기**로 JSON을 확인하세요. **음식 종류** 필터는 저장한 목록을 골라 보여 줍니다. [음식 추천 앱](../app2.py)

`.venv`를 활성화한 터미널에서 `python -m streamlit run app.py`를 실행하세요. 다른 예제를 열 때는 `app.py` 자리에 파일 경로를 넣으면 됩니다. 다음 앱을 시작하기 전에 터미널에서 `Ctrl+C`로 서버를 멈추세요.

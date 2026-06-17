import streamlit as st

st.title("🤖 나만의 간단한 AI 대화창")
st.write("스트림릿으로 만든 대화방에 오신 것을 환영합니다!")

# 대화 기록을 저장할 바구니 만들기
if "messages" not in st.session_state:
    st.session_state.messages = []

# 기존에 주고받았던 대화 화면에 그려주기
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# 사용자 입력창 만들고 글 받기
if user_input := st.chat_input("AI에게 메시지를 보내보세요!"):
    # 1. 내가 보낸 글 화면에 띄우기
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # 2. AI의 답변 만들기 (우선 테스트용 자동 앵무새 답변)
    ai_response = f"당신이 보낸 메시지: '{user_input}'를 잘 받았습니다! 챗봇이 정상 작동 중입니다."
    with st.chat_message("assistant"):
        st.write(ai_response)
    st.session_state.messages.append({"role": "assistant", "content": ai_response})

import streamlit as st

def login_initial():
    if "login" not in st.session_state:
        st.session_state.login = False

def user_login():
    if st.session_state.user_id == "admin" and st.session_state.user_password == "1234":
        st.session_state.login = True
        st.success("로그인 성공")
    else:
        st.error("로그인 정보가 올바르지 않습니다.")

def user_logout():
        st.session_state.login = False
        if "user_id" in st.session_state:
             del st.session_state.user_id
        if "user_password" in st.session_state:
             del st.session_state.user_password

        if "quiz_number" in st.session_state:
             del st.session_state.quiz_number
        if "score" in st.session_state:
             del st.session_state.score
        if "answer_submitted" in st.session_state:
             del st.session_state.answer_submitted

def login_screen():
    if not st.session_state.login:
        st.title('로그인')
        st.text_input('ID', key = 'user_id')
        password = st.text_input('Password', type = 'password', key = 'user_password')
        st.button('로그인', on_click = user_login)
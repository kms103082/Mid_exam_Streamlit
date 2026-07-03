import streamlit as st
from app_login import login_initial, user_logout, login_screen
from app_quiz import quiz_initial, quiz_screen

login_initial()
quiz_initial()

if not st.session_state.login:
    st.title('월드컵 퀴즈')
    st.write('이름 : 김민성')
    st.write('학번 : 2022204028')
    st.markdown("---")
    login_screen()
else:
    col1, col2 = st.columns([8, 2])
    with col1:
        st.title("⚽메인 화면 (퀴즈)")
    with col2:
        st.write("") 
        st.button("로그아웃", on_click = user_logout, use_container_width=True)
        
    st.markdown("---")
    
    quiz_screen()

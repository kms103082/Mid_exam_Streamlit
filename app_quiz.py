import streamlit as st
from cache_data import load_quiz_data

def quiz_initial():
    if "quiz_number" not in st.session_state:
        st.session_state.quiz_number = 0
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "answer_submitted" not in st.session_state:
        st.session_state.answer_submitted = False

def quiz_screen():
    quiz_data = load_quiz_data()
    total_quiz = len(quiz_data)
    current_index = st.session_state.quiz_number
    
    if current_index >= total_quiz:
        st.balloons()
        st.success("🎉모든 퀴즈를 풀었습니다!!")
        st.metric(label = "최종 점수", value = f"{st.session_state.score} / {total_quiz}")
        
        if st.button("처음부터 다시 풀기", type = "primary"):
            st.session_state.quiz_number = 0
            st.session_state.score = 0
            st.session_state.quiz_answer_submitted = False
            st.rerun()
            
        return
    
    current_quiz = quiz_data[current_index]

    st.caption(f"문제 {current_index + 1} / {total_quiz}")
    st.subheader(current_quiz["question"])

    user_select = st.radio(
        "정답을 선택하세요 : ",
        current_quiz["options"],
        index = None,
        key = f"quiz_{current_index}",
        disabled = st.session_state.answer_submitted
    )

    st.write("")

    if not st.session_state.answer_submitted:
        if st.button("정답 제출", type = "primary"):
            if user_select is None:
                st.warning("보기를 선택해주세요.")
            else:
                st.session_state.answer_submitted = True
                if user_select == current_quiz["answer"]:
                    st.session_state.score += 1
                st.rerun()

    else:
        if user_select == current_quiz["answer"]:
            st.success("정답입니다!")
            st.markdown("**정답 해설**")
            st.info(current_quiz["answer_explanation"])
        else:
            st.error(f"오답입니다. 정답은 '{current_quiz['answer']}'입니다.")
            st.markdown("**오답 해설**")
            wrong_answer_explanation = current_quiz["wrong_explanation"].get(user_select, "상세 설명이 없습니다.")
            st.warning(wrong_answer_explanation)
        
        st.write("")

        if current_index < total_quiz - 1:
            button_text = "다음 문제"
        else:
            button_text = "최종 결과 보기"
        
        if st.button(button_text):
                st.session_state.quiz_number += 1
                st.session_state.answer_submitted = False
                st.rerun()
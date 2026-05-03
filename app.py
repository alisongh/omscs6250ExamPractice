import streamlit as st
import pandas as pd

st.set_page_config(page_title="OMSCS Exam Practice", layout="centered")
st.title("OMSCS 6250 Exam Practice")

uploaded_file = st.file_uploader("Upload your question file", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    if "index" not in st.session_state:
        st.session_state.index = 0

    if "answers" not in st.session_state:
        st.session_state.answers = {}

    idx = st.session_state.index
    total = len(df)
    q = df.iloc[idx]

    st.markdown(f"### Question {idx + 1} / {total}")
    st.caption(f"Module: {q['Module']}")
    st.write(q["Question"])

    if pd.isna(q["A"]):
        option_keys = ["True", "False"]
        option_labels = {"True": "True", "False": "False"}
    else:
        option_keys = ["A", "B", "C", "D"]
        option_labels = {
            "A": q["A"],
            "B": q["B"],
            "C": q["C"],
            "D": q["D"],
        }

    saved_answer = st.session_state.answers.get(idx)

    choice = st.radio(
        "Select your answer:",
        option_keys,
        index=option_keys.index(saved_answer) if saved_answer in option_keys else None,
        format_func=lambda x: f"{x}. {option_labels[x]}" if x in ["A", "B", "C", "D"] else x,
        key=f"answer_{idx}"
    )

    if choice:
        st.session_state.answers[idx] = choice

    if "Correct Answer" in df.columns and idx in st.session_state.answers:
        user_answer = st.session_state.answers[idx]
        correct_answer = str(q["Correct Answer"]).strip()

        if user_answer == correct_answer:
            st.success("✅ Correct")
        else:
            st.error(f"❌ Incorrect. Correct answer: {correct_answer}")

    col1, col2 = st.columns([1, 1])

    with col1:
        if st.button("⬅ Previous"):
            if st.session_state.index > 0:
                st.session_state.index -= 1
                st.rerun()

    with col2:
        if st.button("Next ➡"):
            if st.session_state.index < total - 1:
                st.session_state.index += 1
                st.rerun()

    answered = len(st.session_state.answers)

    if "Correct Answer" in df.columns:
        correct_count = 0
        for i, ans in st.session_state.answers.items():
            correct = str(df.iloc[i]["Correct Answer"]).strip()
            if ans == correct:
                correct_count += 1

        st.markdown(f"Answered: {answered} / {total}")
        st.markdown(f"Score: {correct_count} / {answered}" if answered > 0 else "Score: 0 / 0")
    else:
        st.markdown(f"Answered: {answered} / {total}")
        st.warning("当前 Excel 没有 Correct Answer 列，所以不能自动判分。")
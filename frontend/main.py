import streamlit as st

st.title("Регистрация")

if "login" not in st.session_state:
    st.session_state["login"] = ""

if "psw" not in st.session_state:
    st.session_state["psw"] = ""
    
st.subheader("Логин")
login = st.text_input(
    "Логин",
    value=st.session_state["login"],
    placeholder="Введите логин..."
)

st.subheader("Пароль")
psw = st.text_input(
    "Пароль",
    value=st.session_state["psw"],
    placeholder="Введите пароль..."
)

if st.button("Другая страница"):
    st.switch_page("pages/another.py")

st.text(f"Ваш пароль: {psw}")
st.text(f"Ваше имя: {login}")

st.session_state["login"] = login
st.session_state["psw"] = psw
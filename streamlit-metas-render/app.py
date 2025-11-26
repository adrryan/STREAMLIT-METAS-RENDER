import streamlit as st
from auth import get_user, check_password
from dashboard import show_dashboard

st.set_page_config(page_title="Metas Corporativas", layout="wide")

if "user" not in st.session_state:
    st.session_state["user"] = None

def login_screen():
    st.title("🔐 Login - Metas (Render)")
    with st.form("login_form"):
        username = st.text_input("Usuário")
        password = st.text_input("Senha", type="password")
        submitted = st.form_submit_button("Entrar")
        if submitted:
            user = get_user(username)
            if user and check_password(password, user['password_hash']):
                st.session_state["user"] = {"id": user["id"], "username": user["username"], "role": user["role"]}
                st.success(f"Bem-vindo {user['username']}")
                st.experimental_rerun()
            else:
                st.error("Usuário ou senha inválidos")

if st.session_state["user"] is None:
    login_screen()
else:
    st.sidebar.title(f"Olá, {st.session_state['user']['username']}")
    if st.sidebar.button("Sair"):
        st.session_state.clear()
        st.experimental_rerun()
    show_dashboard()

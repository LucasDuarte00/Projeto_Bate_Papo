import json
from pathlib import Path
from datetime import datetime

import streamlit as st

ARQUIVO_MENSAGENS = Path("mensagens.json")

st.set_page_config(layout="wide", page_icon="")

def carregar_mensagens(): #Buscar mensagens no arquivo.
    if not ARQUIVO_MENSAGENS.exists():
        return[]

    try:
        with open(ARQUIVO_MENSAGENS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
        
    except json.JSONDecodeError:
        return[]

def salvar_mensagens(mensagens): # Salvar mensagens no arquivo
    with open(ARQUIVO_MENSAGENS, "w", encoding="utf-8") as arquivo:
        json.dump(mensagens, arquivo, indent=4, ensure_ascii=False)

def adicionar_mensagens(username, mensagem): # Adicionar mensagens a lista de mensagens.
    mensagens = carregar_mensagens()

    horario = datetime.now().strftime("%d/%m/%Y,  %H:%M:%S")

    mensagens.insert(0, {"time": horario,
                        "username": username,
                        "mensagem": mensagem})
    salvar_mensagens(mensagens)

st.title("Conversa Ai 🦉")

username = st.sidebar.text_input("Nome de usuário", key="username", value="Anônimo")

@st.fragment(run_every=3)
def renderizar_chat():
    mensagens = carregar_mensagens()

    with st.container(border=True, height=300):
        for msg in mensagens:
            st.write(f"{msg["time"]} - {msg["username"]}: {msg["mensagem"]}")

renderizar_chat()

entrada_mensagem =  st.chat_input("Digite uma mensagem")

if entrada_mensagem:
    adicionar_mensagens(username, entrada_mensagem)
    st.rerun()


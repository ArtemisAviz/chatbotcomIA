# Titulo
# Input do chatbot ( campo de mansagem)
# A cada mensagem enviada:
    # Mostrar a mensagem que o usuário enviou no chat
    # Enviar essa mensagem para a IA responder
    # Aparece na tela a resposta da IA
# Streamlit - frontend e backend
# IA que vamos usar: DeepSeek-R1.0.0
# pip install streamlit openai 
import streamlit as st
import os 
from openai import OpenAI 
import requests 

api_key = st.secrets.get("OPENAI_API_KEY") or os.environ.get("OPENAI_API_KEY")
if not api_key:
    st.error("API key não definida. Defina OPENAI_API_KEY em st.secrets ou na variável de ambiente.")

modelo_ia = OpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1")


st.write("### Bate-papo de um assistente virtual com Redes Neurais Artificiais - MarIA") # markdown

if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

texto_usuario = st.chat_input("Digite sua mensagem aqui...")
texto_resposta_ia = "Olá, sou a MarIA. Como posso ajudar você hoje?"
if texto_usuario:
    st.chat_message("user").write(texto_usuario)
    mensagem_usuario = {"role": "user", "content": texto_usuario}
    st.session_state["lista_mensagens"].append(mensagem_usuario)

    #ia respondeu
    
    resposta_ia = modelo_ia.chat.completions.create(
        model="google/gemma-3-27b-it:free",
        messages=st.session_state["lista_mensagens"],
        stream=False
    )
    texto_resposta_ia = (resposta_ia.choices[0].message.content)
    

    st.chat_message("assistant").write(texto_resposta_ia)
    mensagem_ia = {"role": "assistant", "content": texto_resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)






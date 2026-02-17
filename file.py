import streamlit as st

st.write('Bonjour, créons une application Streamlit ensemble !')
nom= st.text_input('Quel est votre nom ?')
if nom:
    st.success(f'Bonjour {nom} !Bienvenue sur Streamlit.')
age = st.slider('Quel est votre âge ?', 0,100, 25)
st.write(f'Vous avez {age} ans.')   
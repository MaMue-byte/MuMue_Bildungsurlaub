import streamlit as st
#%% packages
 
st.title("Welcher Film ist es?")
 
prompt = st.chat_input("Worum geht es in dem Streifen? Beschreibe ihn...")
if prompt:
    st.write(f"User has sent the following prompt: {prompt}")
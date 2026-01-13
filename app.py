import streamlit as st

st.title("Welcome to the streamlit")
st.write("This is the basic application of the streamlit" )

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.write("Hello" ,name)

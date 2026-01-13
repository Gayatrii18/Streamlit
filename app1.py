import streamlit as st 

st.title("Some basic commands of streamlit")

age = st.slider("Enter your age", 0,25,50,75,100)
city = st.selectbox("Choose your city", ["Mumbai", "pune", "delhi", "benguluru", "Nashik", "Surat"])
agree = st.checkbox("I Agree")

if st.button("Show details"):
    st.write("age :", age)
    st.write("city :", city)
    

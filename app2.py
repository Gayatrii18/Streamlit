import streamlit as st 

st.title("Make a simple calculator")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

operation = st.selectbox("Choose operation", ["add", "sub", "mul", "div"])

if st.button("Calculat"):
    if operation== "add":
        result = num1 + num2
    if operation== "sub":
        result = num1 - num2
    if operation== "mul":
        result = num1 * num2
    if operation== "div":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error"


    st.write("Result =", result)




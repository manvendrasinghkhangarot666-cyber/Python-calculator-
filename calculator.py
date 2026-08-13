import streamlit as st

# Functions
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mult(a, b):
    return a * b

def divi(a, b):
    return a / b


# Title
st.title("Python Calculator")

# History list
if "history" not in st.session_state:
    st.session_state.history = []

# Inputs
num1 = st.number_input("First Number", value=0)
num2 = st.number_input("Second Number", value=0)

operation = st.selectbox(
    "Choose Operation",
    ["+", "-", "*", "/"]
)

# Button
if st.button("Calculate"):

    if operation == "+":
        result = add(num1, num2)

    elif operation == "-":
        result = sub(num1, num2)

    elif operation == "*":
        result = mult(num1, num2)

    elif operation == "/":
        if num2 == 0:
            st.error("Cannot divide by zero")
            st.stop()
        result = divi(num1, num2)

    st.success(f"Result = {result}")

    st.session_state.history.append(
        f"{num1} {operation} {num2} = {result}"
    )

# Show History
st.subheader("History")

for item in st.session_state.history:
    st.write(item)

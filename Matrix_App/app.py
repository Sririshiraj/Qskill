import streamlit as st
import numpy as np

st.set_page_config(page_title="Matrix Operations Tool", layout="centered")

st.title("🧮 Matrix Operations Tool")
st.write("Perform matrix operations interactively using NumPy")

# -------------------------------
# Helper Function
# -------------------------------
def get_matrix(name, rows, cols):
    matrix = []
    st.write(f"Enter values for {name}:")
    
    for i in range(rows):
        row = st.text_input(f"{name} Row {i+1} (space-separated)", key=f"{name}{i}")
        if row:
            matrix.append(list(map(float, row.split())))
    
    if len(matrix) == rows:
        return np.array(matrix)
    return None

# -------------------------------
# Select Operation
# -------------------------------
operation = st.selectbox("Select Operation", [
    "Addition",
    "Subtraction",
    "Multiplication",
    "Transpose",
    "Determinant"
])

# -------------------------------
# Matrix Size Input
# -------------------------------
rows = st.number_input("Number of rows", 1, 5, 2)
cols = st.number_input("Number of columns", 1, 5, 2)

# -------------------------------
# Matrix Inputs
# -------------------------------
A = get_matrix("Matrix A", rows, cols)

if operation in ["Addition", "Subtraction", "Multiplication"]:
    B = get_matrix("Matrix B", rows, cols)
else:
    B = None

# -------------------------------
# Perform Operation
# -------------------------------
if st.button("Calculate"):

    try:
        if A is None:
            st.error("Please enter all rows for Matrix A")
        
        elif operation == "Addition":
            if B is None:
                st.error("Enter Matrix B completely")
            elif A.shape == B.shape:
                result = np.add(A, B)
                st.success("Result:")
                st.write(result)
            else:
                st.error("Matrices must have same dimensions")

        elif operation == "Subtraction":
            if B is None:
                st.error("Enter Matrix B completely")
            elif A.shape == B.shape:
                result = np.subtract(A, B)
                st.success("Result:")
                st.write(result)
            else:
                st.error("Matrices must have same dimensions")

        elif operation == "Multiplication":
            if B is None:
                st.error("Enter Matrix B completely")
            elif A.shape[1] == B.shape[0]:
                result = np.dot(A, B)
                st.success("Result:")
                st.write(result)
            else:
                st.error("Columns of A must equal rows of B")

        elif operation == "Transpose":
            result = np.transpose(A)
            st.success("Transpose:")
            st.write(result)

        elif operation == "Determinant":
            if A.shape[0] == A.shape[1]:
                result = np.linalg.det(A)
                st.success(f"Determinant: {result}")
            else:
                st.error("Matrix must be square")

    except:
        st.error("Invalid input! Please check your values.")
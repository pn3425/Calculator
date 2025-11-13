import streamlit as st

# Set page configuration
st.set_page_config(
    page_title="Simple Calculator",
    page_icon="🧮",
    layout="centered"
)

# App title
st.title("🧮 Simple Calculator")
st.write("A simple calculator built with Streamlit")

# Create two columns for input numbers
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("Enter first number:", value=0.0, format="%.2f")

with col2:
    num2 = st.number_input("Enter second number:", value=0.0, format="%.2f")

# Operation selection
operation = st.selectbox(
    "Choose an operation:",
    ["Addition (+)", "Subtraction (-)", "Multiplication (×)", "Division (÷)"]
)

# Calculate button
if st.button("Calculate", type="primary"):
    try:
        if operation == "Addition (+)":
            result = num1 + num2
            st.success(f"Result: {num1} + {num2} = **{result}**")
        
        elif operation == "Subtraction (-)":
            result = num1 - num2
            st.success(f"Result: {num1} - {num2} = **{result}**")
        
        elif operation == "Multiplication (×)":
            result = num1 * num2
            st.success(f"Result: {num1} × {num2} = **{result}**")
        
        elif operation == "Division (÷)":
            if num2 != 0:
                result = num1 / num2
                st.success(f"Result: {num1} ÷ {num2} = **{result}**")
            else:
                st.error("Error: Division by zero is not allowed!")
    
    except Exception as e:
        st.error(f"An error occurred: {e}")

# Add some spacing
st.write("")
st.write("")

# Additional features section
st.subheader("Quick Operations")

# Create columns for quick operations
col3, col4, col5, col6 = st.columns(4)

with col3:
    if st.button("Clear"):
        st.rerun()

with col4:
    square_num = st.number_input("Square of:", value=0.0, key="square")
    if st.button("Square"):
        result = square_num ** 2
        st.info(f"{square_num}² = **{result}**")

with col5:
    sqrt_num = st.number_input("√ of:", value=0.0, key="sqrt")
    if st.button("Square Root"):
        if sqrt_num >= 0:
            result = sqrt_num ** 0.5
            st.info(f"√{sqrt_num} = **{result:.4f}**")
        else:
            st.error("Cannot calculate square root of negative number!")

with col6:
    percent_num = st.number_input("% of 100:", value=0.0, key="percent")
    if st.button("Percentage"):
        result = (percent_num / 100) * 100
        st.info(f"{percent_num}% of 100 = **{result}**")

# Footer
st.write("---")
st.write("*Built with ❤️ using Streamlit*")
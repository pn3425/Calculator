# Simple Calculator with Streamlit

A simple and user-friendly calculator application built using Python and Streamlit.

## Features

- **Basic Operations**: Addition, Subtraction, Multiplication, Division
- **Quick Operations**: Square, Square Root, Percentage calculations
- **User-friendly Interface**: Clean and intuitive design
- **Error Handling**: Prevents division by zero and handles invalid inputs

## Installation

1. Make sure you have Python installed on your system
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To run the calculator application:

```bash
streamlit run calculator.py
```

The application will open in your default web browser at `http://localhost:8501`

## How to Use

1. **Basic Calculator**:
   - Enter two numbers in the input fields
   - Select an operation from the dropdown menu
   - Click the "Calculate" button to see the result

2. **Quick Operations**:
   - **Square**: Enter a number and click "Square" to calculate its square
   - **Square Root**: Enter a number and click "Square Root" to calculate its square root
   - **Percentage**: Enter a number and click "Percentage" to calculate its percentage of 100
   - **Clear**: Click to refresh the application

## Project Structure

```
Calculator/
├── calculator.py       # Main application file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Technologies Used

- **Python 3.x**: Programming language
- **Streamlit**: Web framework for creating the user interface

## License

This project is open source and available under the MIT License.
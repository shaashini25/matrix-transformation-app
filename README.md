# 2D Matrix Transformation Visualizer

A Python-based desktop application that demonstrates 2D geometric transformations using homogeneous-coordinate matrices.

The application provides an interactive graphical interface to apply transformations to a triangle and observe how its coordinates and position change.

## Features

- **Triangle Visualization:** Displays a triangle on a 2D coordinate plane.
- **Translation:** Moves the triangle by (+3, +2).
- **Rotation:** Rotates the triangle by 90° anticlockwise.
- **Scaling:** Enlarges the triangle by a factor of 2 along both axes.
- **Shearing:** Applies horizontal and vertical shearing.
- **Recover Original:** Uses the inverse of the combined transformation matrix to recover the original coordinates.
- **Reset:** Restores the triangle to its initial state.

## Technologies Used

- Python 3
- Tkinter – Graphical User Interface
- NumPy – Matrix calculations
- Matplotlib – Graph plotting

## Project Structure

```text
MATRIX_APP/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Install the required packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

## How to Run

Run the following command in the project folder:

```bash
python app.py
```

## How to Use

1. Launch the application to display the triangle.
2. Select a transformation.
3. Enter the required values.
4. Click the corresponding Apply button.
5. Use Recover Original to reverse the accumulated transformations.
6. Use Reset to return to the initial triangle.

## Learning Objectives

This project demonstrates:

- Homogeneous coordinate representation.
- 2D transformation matrices.
- Sequential matrix multiplication.
- Inverse matrix calculations.
- Basic graphical application development using Python.

## Project Purpose

The purpose of this project is to understand how mathematical matrices are used in computer graphics through an interactive desktop application.
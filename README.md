Console CRUD Application – Python & MySQL
📌 Description

This project is a console-based CRUD application developed in Python that connects to a MySQL database using the PyMySQL library. It allows users to manage records through an interactive menu by performing create, read, update, and delete operations.

🚀 Features

Create new users (name and phone number)

Read and display all users from the database

Update existing user information

Delete users by ID

Persistent data storage using MySQL

Proper error handling and safe database connection management

🛠 Technologies Used

Python 3

MySQL

PyMySQL

SQL

📂 Database Structure

The application expects a table named usuarios with the following structure:

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    telefono VARCHAR(20)
);

⚙️ How It Works

The program establishes a connection to a remote MySQL database.

A console menu is displayed to the user.

Based on the selected option, the corresponding SQL query is executed.

Changes are committed to the database in real time.

The database connection is safely closed when the program exits.

▶️ How to Run

Install dependencies:

pip install pymysql


Make sure your MySQL database is running and accessible.

Update the database connection credentials if necessary.

Run the program:

python main.py

🎯 Purpose

This project demonstrates backend fundamentals, including database connectivity, SQL query execution, user input handling, and structured program flow. It serves as a solid foundation for building REST APIs or web-based applications in the future.

📌 Future Improvements

Input validation

Password-protected users

Migration to a REST API (Flask / FastAPI)

Logging system

Environment variables for credentials

Developed by: Luis Fernando Agamez Atehortua

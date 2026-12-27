# Simple Banking Backend

A Simple Banking Backend application developed using **Python, FastAPI, and SQLite**. This project provides REST APIs to manage customers and bank accounts.

## Features

- Create and manage customers
- Create and manage bank accounts
- Perform CRUD operations
- REST API development using FastAPI
- Database integration using SQLAlchemy
- Interactive API documentation using Swagger UI

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Uvicorn

## Project Structure

```text
Banking_project/
│
├── main.py
├── crud.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/aghavshalini/Simple-Banking-Backend.git
```

2. Navigate to the project folder:

```bash
cd Simple-Banking-Backend
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the server, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Author

**Shalini Aghav**

GitHub: [aghavshalini](https://github.com/aghavshalini)

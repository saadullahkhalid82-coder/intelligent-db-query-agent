import sqlite3
from pathlib import Path

DB_PATH = Path("company.db")


def create_database() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        # Enable foreign keys
        cursor.execute("PRAGMA foreign_keys = ON;")

        
        cursor.executescript("""
        CREATE TABLE IF NOT EXISTS departments (
            department_id INTEGER PRIMARY KEY,
            department_name TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department_id INTEGER,
            FOREIGN KEY(department_id) REFERENCES departments(department_id)
        );

        CREATE TABLE IF NOT EXISTS salaries (
            salary_id INTEGER PRIMARY KEY,
            employee_id INTEGER,
            salary REAL NOT NULL,
            FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
        );

        CREATE TABLE IF NOT EXISTS projects (
            project_id INTEGER PRIMARY KEY,
            employee_id INTEGER,
            project_name TEXT NOT NULL,
            FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
        );
        """)
        

        cursor.executemany(
            "INSERT OR IGNORE INTO departments VALUES (?, ?)",
            [
                (1, "IT"),
                (2, "HR"),
                (3, "Finance"),
            ],
        )

        cursor.executemany(
            "INSERT OR IGNORE INTO employees VALUES (?, ?, ?)",
            [
                (1, "Alice", 1),
                (2, "Bob", 2),
                (3, "Charlie", 1),
                (4, "Diana", 3),
                (5, "Ethan", 1),
                (6, "Sophia", 2),
                (7, "Liam", 3),
                (8, "Olivia", 1),
                (9, "Noah", 2),
                (10, "Emma", 3),
                (11, "Ava", 1),
                (12, "William", 2),
                (13, "James", 3),
                (14, "Isabella", 1),
                (15, "Lucas", 2),
                (16, "Mia", 3),
                (17, "Benjamin", 1),
                (18, "Charlotte", 2),
                (19, "Henry", 3),
                (20, "Amelia", 1),
                (21, "Alexander", 2),
                (22, "Harper", 3),
                (23, "Daniel", 1),
                (24, "Ella", 2),
                (25, "Matthew", 3),
            ],
        )

        cursor.executemany(
            "INSERT OR IGNORE INTO salaries VALUES (?, ?, ?)",
            [
                (1, 1, 90000),
                (2, 2, 60000),
                (3, 3, 85000),
                (4, 4, 95000),
                (5, 5, 88000),
                (6, 6, 62000),
                (7, 7, 97000),
                (8, 8, 91000),
                (9, 9, 65000),
                (10, 10, 99000),
                (11, 11, 87000),
                (12, 12, 60000),
                (13, 13, 94000),
                (14, 14, 92000),
                (15, 15, 61000),
                (16, 16, 98000),
                (17, 17, 96000),
                (18, 18, 63000),
                (19, 19, 93000),
                (20, 20, 89000),
                (21, 21, 64000),
                (22, 22, 97000),
                (23, 23, 91000),
                (24, 24, 62000),
                (25, 25, 95000),
            ],
        )

        cursor.executemany(
            "INSERT OR IGNORE INTO projects VALUES (?, ?, ?)",
            [
                (1, 1, "AI System"),
                (2, 1, "Database Migration"),
                (3, 2, "Recruitment Tool"),
                (4, 4, "Financial Forecasting"),
                (5, 5, "Cloud Migration"),
                (6, 6, "HR Analytics"),
                (7, 7, "Financial Dashboard"),
                (8, 8, "API Development"),
                (9, 9, "Employee Portal"),
                (10, 10, "Risk Modeling"),
                (11, 11, "ML Pipeline"),
                (12, 12, "Recruitment Automation"),
                (13, 13, "Budget Forecast"),
                (14, 14, "Data Warehouse"),
                (15, 15, "Payroll System"),
                (16, 16, "Fraud Detection"),
                (17, 17, "Backend Optimization"),
                (18, 18, "HR Chatbot"),
                (19, 19, "Revenue Analysis"),
                (20, 20, "Frontend Revamp"),
                (21, 21, "Compliance Tool"),
                (22, 22, "Investment Strategy"),
                (23, 23, "System Monitoring"),
                (24, 24, "Onboarding Platform"),
                (25, 25, "ETL Automation"),
            ],
        )

        conn.commit()

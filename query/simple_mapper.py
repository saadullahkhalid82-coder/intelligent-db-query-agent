import re


def simple_query_to_sql(query: str) -> str | None:
    q = query.lower().strip()

    if q in {"show all employees", "list all employees"}:
        return "SELECT employee_id, name FROM employees;"

    if q in {"show all departments", "list all departments"}:
        return "SELECT department_id, department_name FROM departments;"

    if q in {"show all projects"}:
        return "SELECT employee_id, project_name FROM projects;"


    match = re.match(r"show details of employee (.+)", q)
    if match:
        name = match.group(1).title()
        return f"""
        SELECT e.employee_id,
               e.name,
               d.department_name,
               s.salary
        FROM employees e
        JOIN departments d ON e.department_id = d.department_id
        JOIN salaries s ON e.employee_id = s.employee_id
        WHERE e.name = '{name}';
        """

    match = re.match(r"show salary of employee (.+)", q)
    if match:
        name = match.group(1).title()
        return f"""
        SELECT e.name,
               s.salary
        FROM employees e
        JOIN salaries s ON e.employee_id = s.employee_id
        WHERE e.name = '{name}';
        """

    match = re.match(r"(show|get) (details of )?employee (with )?id (\d+)", q)
    if match:
        emp_id = int(match.group(4))
        return f"""
        SELECT e.employee_id,
               e.name,
               d.department_name,
               s.salary,
               p.project_name
        FROM employees e
        JOIN departments d ON e.department_id = d.department_id
        JOIN salaries s ON e.employee_id = s.employee_id
        LEFT JOIN projects p ON e.employee_id = p.employee_id
        WHERE e.employee_id = {emp_id};
        """

    match = re.match(r"show salary of employee id (\d+)", q)
    if match:
        emp_id = int(match.group(1))
        return f"""
        SELECT e.employee_id,
               e.name,
               s.salary
        FROM employees e
        JOIN salaries s ON e.employee_id = s.employee_id
        WHERE e.employee_id = {emp_id};
        """

    match = re.match(
        r"show average salary per department for departments with more than (\d+) employees",
        q
    )
    if match:
        min_count = int(match.group(1))
        return f"""
        SELECT d.department_name,
               AVG(s.salary) AS average_salary
        FROM departments d
        JOIN employees e ON d.department_id = e.department_id
        JOIN salaries s ON e.employee_id = s.employee_id
        GROUP BY d.department_id
        HAVING COUNT(e.employee_id) > {min_count};
        """

    return None

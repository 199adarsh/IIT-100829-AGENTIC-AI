# Day 02 - Assignment 03: Employee CSV Analysis with pandasql
# Loads emp_hdr.csv into a Pandas DataFrame and runs SQL queries using pandasql.

import os
import pandas as pd
import pandasql as ps


def main():
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "emp_hdr.csv")
    emp_df = pd.read_csv(csv_path)

    print("=== Loaded Employee Data ===")
    print(emp_df)

    # A. Display employees with salary between 1500 and 2000 in descending order of salary
    query_a = """
        SELECT *
        FROM emp
        WHERE sal BETWEEN 1500 AND 2000
        ORDER BY sal DESC
    """
    print("\n=== A. Employees with salary between 1500 and 2000 (DESC) ===")
    print(ps.sqldf(query_a, {"emp": emp_df}))

    # B. Display all employees sorted by deptno ASC, job ASC, and sal DESC
    query_b = """
        SELECT *
        FROM emp
        ORDER BY deptno ASC, job ASC, sal DESC
    """
    print("\n=== B. Employees sorted by deptno ASC, job ASC, sal DESC ===")
    print(ps.sqldf(query_b, {"emp": emp_df}))

    # C. Display jobwise count, total salary, average salary, max salary, and min salary
    query_c = """
        SELECT
            job,
            COUNT(*) AS num_employees,
            SUM(sal) AS total_salary,
            AVG(sal) AS avg_salary,
            MAX(sal) AS max_salary,
            MIN(sal) AS min_salary
        FROM emp
        GROUP BY job
    """
    print("\n=== C. Jobwise Salary Summary ===")
    print(ps.sqldf(query_c, {"emp": emp_df}))


if __name__ == "__main__":
    main()

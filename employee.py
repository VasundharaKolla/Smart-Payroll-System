import mysql.connector


def add_employee(conn):
    try:
        cursor = conn.cursor()
        print("\n--- Add New Employee ---")
        name = input("Name: ")
        dept = input("Department: ")
        desig = input("Designation: ")
        basic = float(input("Basic Salary: "))
        hra = float(input("HRA: ") or 0)
        allow = float(input("Allowances: ") or 0)
        bonus = float(input("Bonus: ") or 0)
        deduct = float(input("Deductions: ") or 0)

        query = """INSERT INTO employees 
                   (name, department, designation, basic_salary, hra, allowances, bonus, deductions) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        values = (name, dept, desig, basic, hra, allow, bonus, deduct)

        cursor.execute(query, values)
        conn.commit()
        print(f"[+] Employee '{name}' added successfully! ID: {cursor.lastrowid}")
    except ValueError:
        print("[!] Invalid input. Salary fields must be numbers.")
    except Exception as e:
        print(f"[!] Error adding employee: {e}")
    finally:
        cursor.close()


def view_employees(conn):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT emp_id, name, department, designation, basic_salary FROM employees")
        records = cursor.fetchall()

        print("\n--- Employee List ---")
        print(f"{'ID':<5} | {'Name':<20} | {'Dept':<15} | {'Designation':<20} | {'Basic Salary'}")
        print("-" * 80)
        for row in records:
            print(f"{row[0]:<5} | {row[1]:<20} | {row[2]:<15} | {row[3]:<20} | {row[4]:.2f}")
    except Exception as e:
        print(f"[!] Error fetching employees: {e}")
    finally:
        cursor.close()


def delete_employee(conn):
    try:
        emp_id = int(input("Enter Employee ID to delete: "))
        cursor = conn.cursor()
        cursor.execute("DELETE FROM employees WHERE emp_id = %s", (emp_id,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"[+] Employee ID {emp_id} deleted successfully.")
        else:
            print("[-] Employee not found.")
    except Exception as e:
        print(f"[!] Error deleting employee: {e}")
    finally:
        cursor.close()
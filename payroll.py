def process_payroll(conn):
    try:
        emp_id = int(input("Enter Employee ID to process payroll: "))
        month_year = input("Enter Month/Year (YYYY-MM): ")

        cursor = conn.cursor(dictionary=True)

        # 1. Fetch Employee Details
        cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
        emp = cursor.fetchone()
        if not emp:
            print("[-] Employee not found.")
            return

        # 2. Calculate Absent Days for the given month
        query_att = """SELECT COUNT(*) as absent_days FROM attendance 
                       WHERE emp_id = %s AND status IN ('Absent', 'Leave') AND record_date LIKE %s"""
        cursor.execute(query_att, (emp_id, f"{month_year}%"))
        absent_days = cursor.fetchone()['absent_days']

        # 3. Salary Logic
        # Assuming a standard 30-day month for per-day salary deduction
        daily_wage = emp['basic_salary'] / 30
        leave_deduction = daily_wage * absent_days

        gross = emp['basic_salary'] + emp['hra'] + emp['allowances'] + emp['bonus']
        total_deductions = emp['deductions'] + leave_deduction
        net_salary = gross - total_deductions

        # 4. Store in Database
        query_pay = """INSERT INTO payroll 
                       (emp_id, month_year, gross_salary, leave_deductions, net_salary) 
                       VALUES (%s, %s, %s, %s, %s)"""
        cursor.execute(query_pay, (emp_id, month_year, gross, leave_deduction, net_salary))
        conn.commit()

        print(f"[+] Payroll processed successfully for {emp['name']} ({month_year}).")

        # 5. Display Payslip
        _generate_payslip(emp, month_year, absent_days, gross, total_deductions, net_salary)

    except Exception as e:
        print(f"[!] Error processing payroll: {e}")
    finally:
        if 'cursor' in locals():
            cursor.close()


def _generate_payslip(emp, month_year, absent_days, gross, deductions, net):
    print("\n" + "=" * 40)
    print(" " * 12 + "SALARY PAYSLIP")
    print("=" * 40)
    print(f"Employee ID : {emp['emp_id']}")
    print(f"Name        : {emp['name']}")
    print(f"Designation : {emp['designation']}")
    print(f"Month       : {month_year}")
    print("-" * 40)
    print(f"Basic Salary: Rs. {emp['basic_salary']:.2f}")
    print(f"HRA         : Rs. {emp['hra']:.2f}")
    print(f"Allowances  : Rs. {emp['allowances']:.2f}")
    print(f"Bonus       : Rs. {emp['bonus']:.2f}")
    print(f"Gross Salary: Rs. {gross:.2f}")
    print("-" * 40)
    print(f"Fixed Deduct: Rs. {emp['deductions']:.2f}")
    print(f"Days Absent : {absent_days}")
    print(f"Leave Deduct: Rs. {(deductions - emp['deductions']):.2f}")
    print("-" * 40)
    print(f"NET SALARY  : Rs. {net:.2f}")
    print("=" * 40 + "\n")


def view_payroll(conn):
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT p.payroll_id, e.name, p.month_year, p.gross_salary, p.net_salary 
            FROM payroll p JOIN employees e ON p.emp_id = e.emp_id
        """)
        records = cursor.fetchall()

        print("\n--- Payroll History ---")
        print(f"{'ID':<5} | {'Name':<20} | {'Month':<10} | {'Gross':<10} | {'Net'}")
        print("-" * 65)
        for row in records:
            print(f"{row[0]:<5} | {row[1]:<20} | {row[2]:<10} | {row[3]:<10.2f} | {row[4]:.2f}")
    except Exception as e:
        print(f"[!] Error fetching payroll: {e}")
    finally:
        if 'cursor' in locals():
            cursor.close()
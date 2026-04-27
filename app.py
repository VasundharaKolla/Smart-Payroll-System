import sys
from db_config import get_connection
from employee import add_employee, view_employees, delete_employee
from attendance import mark_attendance
from payroll import process_payroll, view_payroll

def display_menu():
    print("\n" + "*"*35)
    print("   SMART PAYROLL SYSTEM")
    print("*"*35)
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Delete Employee")
    print("4. Mark Attendance")
    print("5. Process Payroll & Generate Payslip")
    print("6. View Payroll History")
    print("7. Exit")
    print("*"*35)

def main():
    conn = get_connection()
    if not conn:
        print("Exiting due to database connection failure.")
        sys.exit(1)

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            add_employee(conn)
        elif choice == '2':
            view_employees(conn)
        elif choice == '3':
            delete_employee(conn)
        elif choice == '4':
            mark_attendance(conn)
        elif choice == '5':
            process_payroll(conn)
        elif choice == '6':
            view_payroll(conn)
        elif choice == '7':
            print("Closing application. Goodbye!")
            conn.close()
            break
        else:
            print("[!] Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
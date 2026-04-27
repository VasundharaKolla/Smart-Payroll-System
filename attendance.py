from datetime import date


def mark_attendance(conn):
    try:
        emp_id = int(input("Enter Employee ID: "))
        record_date = input("Enter Date (YYYY-MM-DD) or press Enter for today: ")
        if not record_date:
            record_date = date.today().strftime('%Y-%m-%d')

        print("Status options: 1. Present  2. Absent  3. Leave")
        choice = input("Select Status (1/2/3): ")
        status_map = {'1': 'Present', '2': 'Absent', '3': 'Leave'}
        status = status_map.get(choice)

        if not status:
            print("[!] Invalid status choice.")
            return

        cursor = conn.cursor()
        query = "INSERT INTO attendance (emp_id, record_date, status) VALUES (%s, %s, %s)"
        cursor.execute(query, (emp_id, record_date, status))
        conn.commit()
        print(f"[+] Attendance marked as {status} for Employee {emp_id} on {record_date}.")
    except Exception as e:
        print(f"[!] Error marking attendance: {e}")
    finally:
        if 'cursor' in locals():
            cursor.close()
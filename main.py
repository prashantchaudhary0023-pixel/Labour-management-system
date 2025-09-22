import os
import csv
from services.labour_service import LabourService
from services.attendance_service import AttendanceService

def main():
    labour_service = LabourService()
    attendance_service = AttendanceService()

    while True:
        print("\n ---Labour Management---")
        print("1. Add Labour")
        print("2. List Labours")
        print("3. Mark Attendance")
        print("4. View Attendance (by labour and month)")
        print("5. Monthly Summary (by labour and month) + Export CSV")
        print("6. Update Labour")
        print("7. Delete Labour")
        print("8. Exit")

        choice = input("Enter choice: ").strip()
        
        try:
            if choice == "1":
                labour_id = input("Enter Labour ID: ").strip()
                if labour_service.get_labour_by_id(labour_id):
                    print(f"Labour ID '{labour_id}' already exists!")
                    continue

                name = input("Enter Name: ").strip()
                daily_wage = input("Enter Daily Wage: ").strip()
                if not daily_wage.replace(".", "", 1).isdigit():
                    print("Invalid daily wage. Must be a number.")
                    continue

                daily_wage = float(daily_wage)
                labour_service.add_labour(labour_id, name, daily_wage)
                print("Labour Added Successfully!")

            elif choice == "2":
                labours = labour_service.list_labours()
                if not labours:
                    print("No labours found.")
                else:
                    print("\nLabour List:")
                    for r in labours:
                        print(f"{r.labour_id} | {r.name} | daily_wage={r.daily_wage}")

            elif choice == "3":
                labour_id = input("Labour ID: ").strip()
                date = input("Date (YYYY-MM-DD): ").strip()
                hours = input("Hours Worked: ").strip()
                if not hours.replace(".", "", 1).isdigit():
                    print("Invalid hours. Must be a number.")
                    continue
                hours = float(hours)
                attendance_service.mark_attendance(labour_id, date, hours)
                print("Attendance recorded.")

            elif choice == "4":
                labour_id = input("Labour ID: ").strip()
                year = input("Year (e.g., 2025): ").strip()
                month = input("Month (1-12): ").strip()
                if not (year.isdigit() and month.isdigit()):
                    print("Invalid year or month.")
                    continue
                year, month = int(year), int(month)

                rows = attendance_service.get_attendance(labour_id, year, month)
                if not rows:
                    print("No records found.")
                else:
                    print("\nAttendance Records:")
                    for r in sorted(rows, key=lambda x: x.date):
                        print(f"{r.date} | hours={r.hours} | overtime={r.overtime}")

            elif choice == "5":
                labour_id = input("Labour ID: ").strip()
                year = input("Year (e.g., 2025): ").strip()
                month = input("Month (1-12): ").strip()
                if not (year.isdigit() and month.isdigit()):
                    print("Invalid year or month.")
                    continue
                year, month = int(year), int(month)

                summary = attendance_service.monthly_summary(labour_id, year, month)
                hourly_rate = summary['daily_wage'] / 8
                overtime_pay = summary['total_overtime_hours'] * hourly_rate
                total_pay = (summary['days_worked'] * summary['daily_wage']) + overtime_pay

                print(f"\nSummary for {summary['name']} ({summary['labour_id']}) "
                      f"{summary['year']}-{summary['month']:02d}:")
                print(f" Days worked: {summary['days_worked']}")
                print(f" Total hours: {summary['total_hours']}")
                print(f" Overtime hours: {summary['total_overtime_hours']}")
                print(f" Daily wage: {summary['daily_wage']}")
                print(f" Overtime pay: {overtime_pay:.2f}")
                print(f" Total pay (including overtime): {total_pay:.2f}")

                # --- Export CSV ---
                os.makedirs("reports", exist_ok=True)
                filename = f"reports/monthly_summary_{labour_id}_{year}_{month}.csv"
                with open(filename, mode="w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["Labour ID","Name","Year","Month",
                                     "Days Worked","Total Hours","Overtime Hours",
                                     "Daily Wage","Overtime Pay","Total Pay"])
                    writer.writerow([summary['labour_id'], summary['name'], summary['year'],
                                     summary['month'], summary['days_worked'], summary['total_hours'],
                                     summary['total_overtime_hours'], summary['daily_wage'],
                                     round(overtime_pay,2), round(total_pay,2)])
                print(f"Monthly summary exported to '{filename}'")

            elif choice == "6":
                labour_id = input("Enter Labour ID to update: ").strip()
                new_name = input("Enter new name: ").strip()
                new_wage = input("Enter new daily wage: ").strip()
                if not new_wage.replace(".", "", 1).isdigit():
                    print("Invalid daily wage. Must be a number.")
                    continue
                new_wage = float(new_wage)
                if labour_service.update_labour(labour_id, new_name, new_wage):
                    print("Labour updated successfully.")
                else:
                    print("Failed to update labour.")

            elif choice == "7":
                labour_id = input("Enter Labour ID to delete: ").strip()
                confirm = input(f"Are you sure you want to delete labour {labour_id}? (y/n): ").strip().lower()
                if confirm == "y":
                    if labour_service.delete_labour(labour_id):
                        print("Labour deleted successfully.")
                    else:
                        print("Failed to delete labour.")
                else:
                    print("Delete cancelled.")


            elif choice == "8":
                print("Bye!")
                break

            else:
                print("Invalid Choice!")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()


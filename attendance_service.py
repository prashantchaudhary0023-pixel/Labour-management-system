from typing import List, Dict
from models.attendance import AttendanceRecord
from repositories.attendance_repository import AttendanceRepository
from repositories.labour_repository import LabourRepository

class AttendanceService:
    def __init__(self):
        self.repo = AttendanceRepository()
        self.labour_repo = LabourRepository()

    def mark_attendance(self, labour_id: str, date: str, hours: float) -> None:
        if not self.labour_repo.exists(labour_id):
            raise ValueError(f"Labour ID '{labour_id}' not found. Add labour first")
        AttendanceRecord.validate_date(date)
        if hours < 0:
            raise ValueError("Hours cannot be negative")
        rec = AttendanceRecord(labour_id=labour_id, date=date, hours=hours)
        self.repo.add_record(rec)

    def get_attendance(self, labour_id: str, year: int, month: int) -> List[AttendanceRecord]:
        return self.repo.get_by_labour_and_month(labour_id, year, month)
    
    def monthly_summary(self, labour_id: str, year: int, month: int) -> Dict:
        rows = self.get_attendance(labour_id, year, month)
        total_hours = sum(r.hours for r in rows)
        total_ot = sum(r.overtime for r in rows)
        days_worked = len(rows)

        labour = self.labour_repo.get_by_id(labour_id)
        daily_wage = labour.daily_wage if labour else 0.0
        name = labour.name if labour else "Unknown"

        return {
            "labour_id": labour_id,
            "name": name,
            "year": year,
            "month": month,
            "days_worked": days_worked,
            "total_hours": total_hours,
            "total_overtime_hours": total_ot,
            "daily_wage": daily_wage
        }

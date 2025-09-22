import csv
import os
from typing import List
from models.attendance import AttendanceRecord

class AttendanceRepository:
    FILE_PATH = "attendance.csv"
    HEADERS = ["labour_id", "date", "hours", "overtime"]

    def __init__(self):
        if not os.path.exists(self.FILE_PATH):
            with open(self.FILE_PATH, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=self.HEADERS)
                writer.writeheader()

    def add_record(self, record: AttendanceRecord) -> None:
        with open(self.FILE_PATH, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=self.HEADERS)
            writer.writerow(record.to_dict())

    def get_all(self) -> List[AttendanceRecord]:
        records = []
        with open(self.FILE_PATH, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append(AttendanceRecord(
                    labour_id=row["labour_id"],
                    date=row["date"],
                    hours=float(row["hours"])
                ))
        return records

    def get_by_labour_and_month(self, labour_id: str, year: int, month: int) -> List[AttendanceRecord]:
        records = []
        for record in self.get_all():
            if record.labour_id != labour_id:
                continue
            y, m, _ = record.date.split("-")
            if int(y) == year and int(m) == month:
                records.append(record)
        return records

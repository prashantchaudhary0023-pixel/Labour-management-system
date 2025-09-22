from dataclasses import dataclass
from datetime import datetime

STANDARD_DAILY_HOURS = 8.0

@dataclass
class AttendanceRecord:
    labour_id: str
    date: str
    hours: float

    def __post_init__(self):
        self.validate_date(self.date)
        if self.hours < 0:
            raise ValueError("Hours worked cannot be negative")

    @property
    def overtime(self) -> float:
        return max(0.0, self.hours - STANDARD_DAILY_HOURS)

    def to_dict(self) -> dict:
        return {
            "labour_id": self.labour_id,
            "date": self.date,
            "hours": self.hours,
            "overtime": self.overtime
        }

    @staticmethod
    def validate_date(date_str: str) -> None:
        datetime.strptime(date_str, "%Y-%m-%d")


    
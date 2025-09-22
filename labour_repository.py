import csv
import os
from models.labour import Labour

class LabourRepository:
    FILE_PATH = "labour_data.csv"
    HEADERS = ["labour_id", "name", "daily_wage"]

    def __init__(self):
        if not os.path.exists(self.FILE_PATH):
            with open(self.FILE_PATH, mode="w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=self.HEADERS)
                writer.writeheader()

    def save(self, labour: Labour):
        with open(self.FILE_PATH, mode="a", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=self.HEADERS)
            writer.writerow(labour.to_dict())

    def get_all(self):
        labours = []
        with open(self.FILE_PATH, mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                labours.append(Labour.from_dict(row))
        return labours

    def exists(self, labour_id: str) -> bool:
        return self.get_by_id(labour_id) is not None

    def get_by_id(self, labour_id: str):
        for labour in self.get_all():
            if labour.labour_id == labour_id:
                return labour
        return None
    
    def update_labour(self, labour_id: str, new_name: str, new_wage: float) -> bool:

        labours = self.get_all()
        updated = False
        with open(self.FILE_PATH, mode="w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=self.HEADERS)
            writer.writeheader()
            for labour in labours:
                if labour.labour_id == labour_id:
                    labour.name = new_name
                    labour.daily_wage = new_wage
                    updated = True
                writer.writerow(labour.to_dict())
        return updated

    def delete_labour(self, labour_id: str) -> bool:
        labours = self.get_all()
        deleted = False
        with open(self.FILE_PATH, mode="w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=self.HEADERS)
            writer.writeheader()
            for labour in labours:
                if labour.labour_id != labour_id:
                    writer.writerow(labour.to_dict())
                else:
                    deleted = True
        return deleted

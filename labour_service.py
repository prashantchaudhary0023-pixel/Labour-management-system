from repositories.labour_repository import LabourRepository
from models.labour import Labour

class LabourService:
    def __init__(self):
        self.repo = LabourRepository()

    def add_labour(self, labour_id: str, name: str, daily_wage: float):
        if self.repo.exists(labour_id):
            raise ValueError(f"Labour with ID {labour_id} already exists")
        labour = Labour(labour_id, name, daily_wage)
        self.repo.save(labour)

    def list_labours(self):
        return self.repo.get_all()

    def get_labour_by_id(self, labour_id: str):
        return self.repo.get_by_id(labour_id)

    def update_labour(self, labour_id: str, new_name: str, new_wage: float):
        if not self.repo.exists(labour_id):
            raise ValueError(f"Labour with ID {labour_id} does not exist")
        if new_wage < 0:
            raise ValueError("Daily wage cannot be negative")
        return self.repo.update_labour(labour_id, new_name, new_wage)

    def delete_labour(self, labour_id: str):
        if not self.repo.exists(labour_id):
            raise ValueError(f"Labour with ID {labour_id} does not exist")
        return self.repo.delete_labour(labour_id)

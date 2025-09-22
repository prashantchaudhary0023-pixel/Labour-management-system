class Labour:
    def __init__(self, labour_id: str, name: str, daily_wage: float):
        if daily_wage < 0:
            raise ValueError("Daily wage cannot be negative")
        self.labour_id = labour_id
        self.name = name
        self.daily_wage = daily_wage

    def to_dict(self) -> dict:
        return {
            "labour_id": self.labour_id,
            "name": self.name,
            "daily_wage": self.daily_wage
        }

    @staticmethod
    def from_dict(data: dict) -> "Labour":
        return Labour(
            labour_id=data["labour_id"],
            name=data["name"],
            daily_wage=float(data["daily_wage"])
        )

    
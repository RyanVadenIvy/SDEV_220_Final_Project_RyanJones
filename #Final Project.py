#Final Project Check-In

class Employee:

    def __init__(self, name: str, role: str, days: list[str]):
        self.name = name
        self.role = role
        self.availability: dict[str, bool] = {day: True for day in days}
        self.shifts_worked = 0

    def in_availability(self, day: str, is_available: bool):
        if day in self.availability:
            self.availability[day] = is_available

    def __repr__(self):
        return f"{self.name} ({self.role})"

class Shift:

    def __init__(self, time_slot: str, role_needed: str, capacity: int):
        self.time_slot = time_slot
        self.role_needed = role_needed
        self.capacity = capacity
        self.assigned: dict[str, Employee] = {}

    @property
    def spots_left(self) -> int:
        return self.capacity - len(self.assigned)

    def add_staff(self, employee: Employee) -> bool:
        if (
            self.spots_left > 0
            and employee.role == self.role_needed
            and employee.name not in self.assigned
        ):
            self.assigned[employee.name] = employee
            if self.time_slot.startswith("9:00 AM"):
                employee.early_shifts_worked += 1
            return True
        return False
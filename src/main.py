from collections import deque
import FreeSimpleGUI as sg


class Employee:
    def __init__(self, name: str, role: str, days: list[str]):
        self.name = name
        self.role = role
        self.availability: dict[str, bool] = {day: True for day in days}
        self.shifts_worked = 0
        self.early_shifts_worked = 0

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
            employee.shifts_worked += 1
            if self.time_slot.startswith("9:00 AM"):
                employee.early_shifts_worked += 1
            return True
        return False


class ScheduleManager:
    def __init__(self):
        self.days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        self.roster: dict[str, Employee] = {}
        self.schedule: dict[str, dict[str, Shift]] = {}

    def add_employee(self, name: str, role: str):
        self.roster[name] = Employee(name, role, self.days)

    def remove_employee(self, name: str):
        self.roster.pop(name, None)

    def _build_empty_day(self) -> dict[str, Shift]:
        return {
            "9am_Prep": Shift("9:00 AM - 4:00 PM", "Prep", capacity=4),
            "9am_Cook": Shift("9:00 AM - 4:00 PM", "Cook", capacity=2),
            "11am_Dish": Shift("11:00 AM - 4:00 PM", "Dishwasher", capacity=1),
            "11am_Cook": Shift("11:00 AM - 4:00 PM", "Cook", capacity=4),
        }

    def generate_schedule(self):
        self.schedule = {day: self._build_empty_day() for day in self.days}

        for emp in self.roster.values():
            emp.shifts_worked = 0
            emp.early_shifts_worked = 0

        by_role = {
            role: [emp for emp in self.roster.values() if emp.role == role]
            for role in ("Cook", "Prep", "Dishwasher")
        }
        cook_rotation = deque(by_role["Cook"])

        for day in self.days:
            day_shifts = self.schedule[day]
            working_today = set()

            for shift_key in ("9am_Cook", "11am_Cook"):
                shift = day_shifts[shift_key]
                for cook in cook_rotation:
                    if cook.availability[day] and cook.name not in working_today:
                        if shift.add_staff(cook):
                            working_today.add(cook.name)

            cook_rotation.rotate(-2)

            for prep in by_role["Prep"]:
                if prep.availability[day] and prep.name not in working_today:
                    if day_shifts["9am_Prep"].add_staff(prep):
                        working_today.add(prep.name)

            for dish in by_role["Dishwasher"]:
                if dish.availability[day] and dish.name not in working_today:
                    if day_shifts["11am_Dish"].add_staff(dish):
                        working_today.add(dish.name)

    def get_gui_table(self) -> dict[str, dict[str, str]]:
        table = {name: {day: "OFF" for day in self.days} for name in self.roster}

        for day, shifts_dict in self.schedule.items():
            for shift in shifts_dict.values():
                for emp_name in shift.assigned:
                    table[emp_name][day] = shift.time_slot
        return table


def build_table_rows(manager: ScheduleManager) -> list[list[str]]:
    manager.generate_schedule()
    gui_data = manager.get_gui_table()
    return [
        [emp_name] + [schedule_row[day] for day in manager.days]
        for emp_name, schedule_row in gui_data.items()
    ]


if __name__ == "__main__":
    manager = ScheduleManager()

    headings = ["Employee"] + manager.days
    rows = build_table_rows(manager)

    layout = [
        [sg.Text("Kitchen Schedule Builder", font=("Helvetica", 16))],
        
        [
            sg.Text("Name:"),
            sg.Input(key="-NAME-", size=(15, 1)),
            sg.Text("Role:"),
            sg.Combo(["Cook", "Prep", "Dishwasher"], default_value="Cook", readonly=True, key="-ROLE-"),
            sg.Button("Add Staff"),
        ],
        
        [
            sg.Text("Select a row below:"),
            sg.Combo(manager.days, default_value="Mon", readonly=True, key="-DAY-"),
            sg.Button("Toggle OFF / Available"),
            sg.Button("Remove Selected Staff"),
        ],
        [
            sg.Table(
                values=rows,
                headings=headings,
                justification="center",
                num_rows=12,
                key="-TABLE-",
                enable_events=True,
                col_widths=[14] + [18] * len(manager.days),
                auto_size_columns=False,
            )
        ],
        [sg.Button("Close")],
    ]

    window = sg.Window("Kitchen Schedule", layout)

    while True:
        event, values = window.read()

        if event in (sg.WIN_CLOSED, "Close"):
            break

        elif event == "Add Staff":
            name = values["-NAME-"].strip()
            role = values["-ROLE-"]
            if name:
                manager.add_employee(name, role)
                rows = build_table_rows(manager)
                window["-TABLE-"].update(values=rows)
                window["-NAME-"].update("")

        elif event == "Toggle OFF / Available":
            selected_indices = values["-TABLE-"]
            if selected_indices:
                emp_name = rows[selected_indices[0]][0]
                day = values["-DAY-"]
                emp = manager.roster[emp_name]
                emp.in_availability(day, not emp.availability[day])
                rows = build_table_rows(manager)
                window["-TABLE-"].update(values=rows)
            else:
                sg.popup("Click an employee row in the table first.")

        elif event == "Remove Selected Staff":
            selected_indices = values["-TABLE-"]
            if selected_indices:
                emp_name = rows[selected_indices[0]][0]
                manager.remove_employee(emp_name)
                rows = build_table_rows(manager)
                window["-TABLE-"].update(values=rows)
            else:
                sg.popup("Click an employee row in the table first.")

    window.close()

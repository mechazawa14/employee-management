class EmployeeManager:
    def __init__(self):
        self.employees = {}

    def add_employee(self, emp_id, name, role):
        if emp_id in self.employees:
            return False  # employee exists
        self.employees[emp_id] = {"name": name, "role": role}
        return True

    def get_employee(self, emp_id):
        return self.employees.get(emp_id, None)

    def delete_employee(self, emp_id):
        if emp_id in self.employees:
            del self.employees[emp_id]
            return True
        return False

    def list_employees(self):
        return self.employees

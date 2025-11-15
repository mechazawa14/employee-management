from employee_manager import EmployeeManager

def test_add_employee():
    manager = EmployeeManager()
    result = manager.add_employee(1, "John", "Developer")
    assert result == True
    assert manager.get_employee(1)["name"] == "John"

def test_add_existing_employee():
    manager = EmployeeManager()
    manager.add_employee(1, "John", "Developer")
    result = manager.add_employee(1, "Mike", "Tester")
    assert result == False

def test_delete_employee():
    manager = EmployeeManager()
    manager.add_employee(1, "John", "Developer")
    result = manager.delete_employee(1)
    assert result == True
    assert manager.get_employee(1) == None

def test_list_employees():
    manager = EmployeeManager()
    manager.add_employee(1, "John", "Developer")
    assert len(manager.list_employees()) == 1

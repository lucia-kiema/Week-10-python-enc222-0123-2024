from abc import ABC, abstractmethod

# Abstract base class
class Employee(ABC):
    def __init__(self, first_name, initial, last_name):
        self.first_name = first_name
        self.initial = initial
        self.last_name = last_name

    @abstractmethod
    def get_salary(self):
        pass

    @abstractmethod
    def display(self):
        pass


# Derived class: SalariedEmployee
class SalariedEmployee(Employee):
    def __init__(self, first_name, initial, last_name, salary):
        super().__init__(first_name, initial, last_name)
        self.salary = salary

    def get_salary(self):
        return self.salary

    def display(self):
        print(f"Salaried Employee: {self.first_name} {self.initial}. {self.last_name} "
              f"| Salary: {self.get_salary()}")


# Derived class: HourlyEmployee
class HourlyEmployee(Employee):
    def __init__(self, first_name, initial, last_name, hours, rate):
        super().__init__(first_name, initial, last_name)
        self.hours = hours
        self.rate = rate

    def get_salary(self):
        return self.hours * self.rate

    def display(self):
        print(f"Hourly Employee: {self.first_name} {self.initial}. {self.last_name} "
              f"| Salary: {self.get_salary()}")


# Test application
employees = [
    SalariedEmployee("John", "A", "Doe", 50000),
    HourlyEmployee("Jane", "B", "Smith", 160, 500)
]

for emp in employees:
    emp.display()

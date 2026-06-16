class Worker:
    def __init__(self, full_name="", position="", salary=0.0, hire_year=2000):
        """
        Конструктор класса Worker.
        """
        self.full_name = full_name
        self.position = position
        self.salary = salary
        self.hire_year = hire_year

    def set_data(self, full_name, position, salary, hire_year):
        """
        Метод для изменения полей класса.
        """
        self.full_name = full_name
        self.position = position
        self.salary = salary
        self.hire_year = hire_year

    def display_info(self):
        """
        Метод для отображения информации о сотруднике.
        """
        return f"{self.full_name} | {self.position} | ЗП: {self.salary} руб. | Год приема: {self.hire_year}"

    def get_experience(self, current_year):
        """
        Метод для расчета стажа работы в организации.
        """
        return current_year - self.hire_year
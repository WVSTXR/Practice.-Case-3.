import worker
import os

def clear_screen():
    """Очистка экрана консоли."""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    workers_list = []
    current_year = 2025  # Установите текущий год

    while True:
        clear_screen()
        print("Меню управления списком сотрудников:")
        print("1. Добавить нового сотрудника")
        print("2. Показать всех сотрудников")
        print("3. Найти сотрудников по стажу")
        print("4. Выйти из программы")

        choice = input("Выберите действие: ")

        if choice == '1':
            clear_screen()
            print("=== Ввод данных нового сотрудника ===")
            name = input("Введите фамилию и инициалы (например, Иванов И.И.): ")
            position = input("Введите название должности: ")
            try:
                salary = float(input("Введите размер зарплаты: "))
                hire_year = int(input("Введите год поступления на работу: "))
                new_worker = worker.Worker(name, position, salary, hire_year)
                workers_list.append(new_worker)
                print("Сотрудник успешно добавлен!")
            except ValueError:
                print("Ошибка: введите корректные числовые данные (зарплату и год).")
            input("Нажмите Enter для продолжения...")

        elif choice == '2':
            clear_screen()
            print("=== Список всех сотрудников ===")
            if not workers_list:
                print("Список сотрудников пуст.")
            else:
                for idx, w in enumerate(workers_list, start=1):
                    print(f"{idx}. {w.display_info()}")
            input("Нажмите Enter для продолжения...")

        elif choice == '3':
            clear_screen()
            print("=== Поиск сотрудников по стажу ===")
            if not workers_list:
                print("Список сотрудников пуст. Сначала добавьте данные.")
                input("Нажмите Enter для продолжения...")
                continue

            try:
                required_experience = int(input("Введите минимальный стаж работы (в годах): "))
                found = False
                print(f"\nСотрудники со стажем более {required_experience} лет:")
                for w in workers_list:
                    experience = w.get_experience(current_year)
                    if experience > required_experience:
                        print(f"- {w.full_name} (стаж: {experience} лет)")
                        found = True

                if not found:
                    print("Сотрудников с таким стажем не найдено.")

            except ValueError:
                print("Ошибка: введите целое число.")
            input("Нажмите Enter для продолжения...")

        elif choice == '4':
            print("Выход из программы.")
            break

        else:
            print("Неверный ввод. Попробуйте снова.")
            input("Нажмите Enter для продолжения...")

if __name__ == "__main__":
    main()
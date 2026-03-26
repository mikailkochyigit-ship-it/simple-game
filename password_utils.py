def calculate_average(grades):
    valid_grades = []

    for g in grades:
        try:
            num = float(g)  # преобразуем в число
            valid_grades.append(num)
        except ValueError:
            print(f"Ошибка: '{g}' не является числом и будет пропущено")

    if len(valid_grades) == 0:
        raise ValueError("Нет корректных оценок")

    total = sum(valid_grades)
    avg = total / len(valid_grades)
    return avg


def check_performance(average):
    if average > 90:
        return "Отлично!"
    elif average > 75:
        return "Хорошо!"
    elif average > 50:
        return "Удовлетворительно!"
    else:
        return "Неудовлетворительно."


# Входные данные
grades = [85, 90, "95", 80, 75, "abc"]

try:
    average_score = calculate_average(grades)
    result = check_performance(average_score)

    print("Средний балл:", average_score)
    print("Результат:", result)

except Exception as e:
    print("Произошла ошибка:", e)
import re 
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:

    # Паттерн пошуку чисел
    pattern = r'\s(\d+\.?\d*)\s'

    # Знаходимо всі відповідності шаблону в тексті
    matches = re.findall(pattern, text)

    # Повертаємо кожне знайдене число як генератор
    for match in matches:
        yield float(match)


def sum_profit(text: str, func: Callable) -> float:
    return sum(func(text))

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
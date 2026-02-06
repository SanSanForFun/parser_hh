from src.json_saver import JSONSaver
from src.vacancy import Vacancy
import os
import json

test_filename = "test_vacancies.json"
saver = JSONSaver(test_filename)


def test_write_data():
    """Тестирование записи данных в файл"""
    vacancies = [
        Vacancy("Python Developer", "https://example.com/vacancy1", 100000, 150000, "Python, Django"),
        Vacancy("Data Scientist", "https://example.com/vacancy2", 120000, 180000, "Machine Learning, Python")
    ]
    saver.write_data(vacancies)

    # Проверка, что файл создан и содержит ожидаемые данные
    assert (os.path.exists(test_filename)) == True
    with open(test_filename, 'r', encoding='utf-8') as file:
        data = json.load(file)
        expected_data = [vacancy.to_dict() for vacancy in vacancies]
        assert data == expected_data

from src.vacancy import Vacancy


def test_init():
    """Тестирование инициализации объекта"""
    vacancy = Vacancy(
        name="Python Developer",
        alternate_url="https://example.com/vacancy1",
        salary_from=100000,
        salary_to=150000,
        requirement="Python"
    )
    assert vacancy.name == "Python Developer"
    assert vacancy.alternate_url == "https://example.com/vacancy1"
    assert vacancy.salary_from == 100000
    assert vacancy.salary_to == 150000
    assert vacancy.requirement == "Python"


def test_str():
    """Тестирование строкового представления объекта"""
    vacancy = Vacancy(
        name="Python Developer",
        alternate_url="https://example.com/vacancy1",
        salary_from=100000,
        salary_to=150000,
        requirement="Python"
    )
    expected_output = (
        "Наименование вакансии: Python Developer\n"
        "Ссылка на вакансию: https://example.com/vacancy1\n"
        "Зарплата: от 100000 до 150000\n"
        "Краткое описание: Python\n"
    )
    assert str(vacancy) == expected_output


def test_lt():
    """Тестирование сравнения объектов"""
    vacancy1 = Vacancy("Name1", "url1", 100000, 150000, "Requirement1")
    vacancy2 = Vacancy("Name2", "url2", 120000, 180000, "Requirement2")
    assert (vacancy1 < vacancy2) == True
    assert (vacancy2 < vacancy1) == False


def test_validate_salary():
    """Тестирование валидации зарплаты"""
    # Случай 1: Полные данные о зарплате
    salary_data = {"from": 100000, "to": 150000}
    salary_from, salary_to = Vacancy._Vacancy__validate_salary(salary_data)
    assert salary_from == 100000
    assert salary_to == 150000


def test_from_hh_dict():
    """Тестирование преобразования списка словарей"""
    vacancies_data = [
        {
            "name": "Python",
            "alternate_url": "https://example.com/vacancy1",
            "salary": {"from": 100000, "to": 150000},
            "snippet": {"requirement": "Python"}
        },
        {
            "name": "Data",
            "alternate_url": "https://example.com/vacancy2",
            "salary": {"from": 120000, "to": 180000},
            "snippet": {"requirement": "Machine Learning"}
        }
    ]
    vacancies_list = Vacancy.from_hh_dict(vacancies_data)

    assert vacancies_list[0].name == "Python"
    assert vacancies_list[0].salary_from == 100000
    assert vacancies_list[1].name == "Data"
    assert vacancies_list[1].salary_to == 180000


def test_to_dict():
    """Тестирование преобразования объекта в словарь"""
    vacancy = Vacancy(
        name="Python",
        alternate_url="https://example.com/vacancy1",
        salary_from=100000,
        salary_to=150000,
        requirement="Python"
    )
    expected_dict = {
        "name": "Python",
        "alternate_url": "https://example.com/vacancy1",
        "salary_from": 100000,
        "salary_to": 150000,
        "requirement": "Python"
    }
    assert vacancy.to_dict() == expected_dict

from src.file_workout import (filter_vacancies, get_top_vacancies)
from src.vacancy import Vacancy


vacancies = [
            Vacancy("Python Developer", "https://example.com/vacancy1", 100000, 150000, "Python, Django"),
            Vacancy("Data Scientist", "https://example.com/vacancy2", 120000, 180000, "Machine Learning, Python"),
            Vacancy("Java Developer", "https://example.com/vacancy3", 80000, 120000, "Java, Spring"),
            Vacancy("DevOps Engineer", "https://example.com/vacancy4", None, None, "Docker, Kubernetes")
        ]


def test_filter_vacancies():
    """Тестирование фильтрации вакансий по ключевым словам"""
    filter_words = ["Python"]
    filtered = filter_vacancies(vacancies, filter_words)
    assert len(filtered) == 2


def test_get_top_vacancies():
    """Тестирование получения топ-N вакансий"""
    top_n = 2
    top_vacancies = get_top_vacancies(vacancies, top_n)
    assert len(top_vacancies) == 2